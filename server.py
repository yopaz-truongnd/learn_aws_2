#!/usr/bin/env python3
"""Local study server: serves this folder AND stores quiz / simulator results.

    python3 server.py            # http://127.0.0.1:8000/
    python3 server.py --port 8080

Only the Python standard library is used. Results are appended to
data/results.jsonl (one JSON object per line, git-ignored).

API (JSON, localhost only)
    POST   /api/result            save one finished quiz / exam attempt
    GET    /api/result            list saved attempts (summaries)  ?source=&limit=
    GET    /api/result/<id>       one attempt with every answer
    DELETE /api/result/<id>       delete one attempt
    DELETE /api/result            delete all attempts
    GET    /api/analysis          weak areas for an AI  ?last=&top=&format=json|text
"""
import argparse
import json
import os
import re
import threading
import time
import uuid
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(ROOT, "data")
DATA_FILE = os.path.join(DATA_DIR, "results.jsonl")
MAX_BODY = 4 * 1024 * 1024
SOURCES = {"simulator", "quiz", "playbook"}
LOCK = threading.Lock()
HOST_OK = re.compile(r"^(localhost|127\.0\.0\.1|\[::1\])(:\d+)?$", re.I)


# ---------------------------------------------------------------- storage
def load_all():
    if not os.path.exists(DATA_FILE):
        return []
    out = []
    with open(DATA_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except ValueError:
                    pass  # skip a damaged line instead of failing everything
    return out


def save_all(records):
    os.makedirs(DATA_DIR, exist_ok=True)
    tmp = DATA_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    os.replace(tmp, DATA_FILE)


def append(record):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(DATA_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")


# ------------------------------------------------------------- validation
def s(v, n=4000):
    return v[:n] if isinstance(v, str) else ""


def letters(v):
    return [x for x in v if isinstance(x, str) and re.fullmatch(r"[A-Z]", x)] if isinstance(v, list) else []


def norm_module(m):
    """'01-AWS-Fundamentals' (quiz folder) and 'AWS Fundamentals' (simulator) are the same module."""
    m = re.sub(r"^\d+[-_ ]*", "", s(m, 200)).replace("-", " ").strip()
    return m


def clean(body):
    """Keep only the fields we know, with sane types and sizes."""
    if not isinstance(body, dict):
        raise ValueError("body must be a JSON object")
    source = body.get("source")
    if source not in SOURCES:
        raise ValueError("source must be one of " + ", ".join(sorted(SOURCES)))
    raw = body.get("answers")
    if not isinstance(raw, list) or not raw:
        raise ValueError("answers must be a non-empty list")
    if len(raw) > 1000:
        raise ValueError("too many answers")
    answers = []
    for a in raw:
        if not isinstance(a, dict):
            raise ValueError("each answer must be an object")
        opts = a.get("options") if isinstance(a.get("options"), dict) else {}
        selected, correct = letters(a.get("selected")), letters(a.get("correct"))
        answers.append({
            "id": s(a.get("id"), 200),
            "module": norm_module(a.get("module")),
            "question": s(a.get("question")),
            "options": {k: s(v, 1000) for k, v in opts.items() if re.fullmatch(r"[A-Z]", str(k))},
            "selected": selected,
            "correct": correct,
            # recomputed here so a client bug cannot skew the statistics
            "isCorrect": bool(selected) and sorted(selected) == sorted(correct),
            "flagged": bool(a.get("flagged")),
            "explanation": s(a.get("explanation"), 3000),
        })
    n_ok = sum(1 for a in answers if a["isCorrect"])
    answered = sum(1 for a in answers if a["selected"])
    secs = body.get("secs")
    return {
        "id": uuid.uuid4().hex[:12],
        "receivedAt": int(time.time() * 1000),
        "source": source,
        "title": s(body.get("title"), 300),
        "mode": s(body.get("mode"), 50),
        "lang": s(body.get("lang"), 10),
        "startedAt": body.get("startedAt") if isinstance(body.get("startedAt"), (int, float)) else None,
        "secs": secs if isinstance(secs, (int, float)) and secs >= 0 else None,
        "correct": n_ok,
        "total": len(answers),
        "answered": answered,
        "pct": round(100 * n_ok / len(answers)),
        "answers": answers,
    }


def summary(r):
    return {k: r.get(k) for k in ("id", "receivedAt", "source", "title", "mode", "lang", "secs", "correct", "total", "answered", "pct")}


# --------------------------------------------------------------- analysis
def analyse(records, last, top):
    records = sorted(records, key=lambda r: r["receivedAt"])[-last:]
    mods, qs = {}, {}
    for r in records:
        for a in r["answers"]:
            if not a["selected"]:
                continue  # unanswered: not evidence either way
            m = mods.setdefault(a["module"] or "?", {"module": a["module"] or "?", "answered": 0, "correct": 0})
            m["answered"] += 1
            m["correct"] += a["isCorrect"]
            key = (a["module"], a["id"] or a["question"][:80])
            q = qs.setdefault(key, {"id": a["id"], "module": a["module"], "seen": 0, "wrong": 0, "lastCorrect": None,
                                    "flagged": 0, "latest": a})
            q["seen"] += 1
            q["wrong"] += not a["isCorrect"]
            q["flagged"] += a["flagged"]
            q["lastCorrect"] = a["isCorrect"]
            q["latest"] = a
    modules = sorted(({**m, "accuracy": round(100 * m["correct"] / m["answered"])} for m in mods.values()),
                     key=lambda m: m["accuracy"])
    weak = [q for q in qs.values() if q["wrong"]]
    # repeated mistakes first, then still-wrong, then most recent evidence
    weak.sort(key=lambda q: (-q["wrong"], q["lastCorrect"] is True, -q["seen"]))
    weak_out = []
    for q in weak[:top]:
        a = q["latest"]
        weak_out.append({"id": q["id"], "module": q["module"], "timesSeen": q["seen"], "timesWrong": q["wrong"],
                         "stillWrong": q["lastCorrect"] is False, "flagged": q["flagged"] > 0,
                         "question": a["question"], "options": a["options"], "yourAnswer": a["selected"],
                         "correctAnswer": a["correct"], "explanation": a["explanation"]})
    ans = sum(m["answered"] for m in modules)
    ok = sum(m["correct"] for m in modules)
    return {
        "attemptsAnalysed": len(records),
        "questionsAnswered": ans,
        "overallAccuracy": round(100 * ok / ans) if ans else None,
        "trend": [{"title": r["title"], "source": r["source"], "pct": r["pct"], "answered": r["answered"],
                   "receivedAt": r["receivedAt"]} for r in records],
        "modules": modules,
        "weakQuestions": weak_out,
    }


def to_prompt(a):
    if not a["attemptsAnalysed"]:
        return "Chưa có kết quả nào được lưu. Hãy làm một bài quiz hoặc giả lập thi trước.\n"
    L = ["# Phân tích kết quả luyện thi AWS SAA-C03", "",
         "Bạn là người hướng dẫn ôn thi AWS Certified Solutions Architect Associate. "
         "Hãy đọc dữ liệu bên dưới và trả lời bằng tiếng Việt:", "",
         "1. Nhận xét ngắn về trình độ hiện tại và xu hướng.",
         "2. Chỉ ra các **kiểu nhầm lẫn** (ví dụ lẫn dịch vụ A với B), không chỉ liệt kê câu sai.",
         "3. Xếp thứ tự ưu tiên các chủ đề cần học trước và giải thích vì sao.",
         "4. Lập kế hoạch 7 ngày, mỗi buổi 15–20 phút, mỗi buổi có một mục tiêu nhỏ (người học khó tập trung).",
         "", "## Tổng quan", "",
         f"- Số lần làm bài: {a['attemptsAnalysed']}; số câu đã trả lời: {a['questionsAnswered']}; "
         f"độ chính xác chung: {a['overallAccuracy']}%", "", "### Các lần làm gần đây (cũ → mới)", ""]
    for t in a["trend"]:
        L.append(f"- {time.strftime('%d/%m %H:%M', time.localtime(t['receivedAt'] / 1000))} · {t['source']} · "
                 f"{t['title']} · {t['pct']}% ({t['answered']} câu đã trả lời)")
    L += ["", "### Độ chính xác theo module (thấp → cao)", ""]
    L += [f"- {m['module']}: {m['accuracy']}% ({m['correct']}/{m['answered']})" for m in a["modules"]]
    L += ["", f"## Các câu sai nhiều nhất ({len(a['weakQuestions'])} câu)", ""]
    for i, q in enumerate(a["weakQuestions"], 1):
        flag = ", hiện vẫn sai" if q["stillWrong"] else ", lần gần nhất đã đúng"
        L += [f"### {i}. [{q['module']}] {q['id']} — sai {q['timesWrong']}/{q['timesSeen']} lần{flag}", "", q["question"], ""]
        L += [f"- {k}. {v}" for k, v in sorted(q["options"].items())]
        L += ["", f"Bạn chọn: {', '.join(q['yourAnswer']) or '(bỏ trống)'} · Đáp án đúng: {', '.join(q['correctAnswer'])}"]
        if q["explanation"]:
            L += ["", "Giải thích: " + q["explanation"].replace("\n", " ")[:600]]
        L.append("")
    return "\n".join(L)


# ----------------------------------------------------------------- server
class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kw):
        super().__init__(*args, directory=ROOT, **kw)

    # -- helpers
    def send_json(self, obj, status=200):
        data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def send_text(self, text):
        data = text.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def err(self, status, msg):
        self.send_json({"error": msg}, status)

    def guard(self, write):
        """Only the local machine may use the API. No CORS headers are sent, and writes must be real
        JSON requests from our own origin, so another website cannot read or change results."""
        if not HOST_OK.match(self.headers.get("Host", "")):
            self.err(403, "bad Host header")
            return False
        if write:
            origin = self.headers.get("Origin")
            if origin and urlparse(origin).netloc != self.headers.get("Host"):
                self.err(403, "cross-origin request refused")
                return False
        return True

    # -- routing
    def route(self, method):
        u = urlparse(self.path)
        path = u.path.rstrip("/")
        if path == "/api" or path.startswith("/api/"):
            if not self.guard(method != "GET"):
                return
            qs = {k: v[0] for k, v in parse_qs(u.query).items()}
            m = re.fullmatch(r"/api/result(?:/([0-9a-f]{12}))?", path)
            if m:
                return getattr(self, "api_result_" + method.lower())(m.group(1), qs)
            if path == "/api/analysis" and method == "GET":
                return self.api_analysis(qs)
            return self.err(404, "unknown endpoint")
        # never serve stored data or git internals as static files
        if re.match(r"^/(data|\.git)(/|$)", path):
            return self.err(404, "not found")
        return None

    def do_GET(self):
        if self.route("GET") is None:
            super().do_GET()

    def do_HEAD(self):
        if re.match(r"^/(api|data|\.git)(/|$)", urlparse(self.path).path):
            return self.err(405, "use GET")
        super().do_HEAD()

    def do_POST(self):
        if self.route("POST") is None:
            self.err(404, "not found")

    def do_DELETE(self):
        if self.route("DELETE") is None:
            self.err(404, "not found")

    # -- endpoints
    def api_result_post(self, rid, qs):
        if rid:
            return self.err(405, "POST /api/result only")
        if "application/json" not in self.headers.get("Content-Type", ""):
            return self.err(415, "Content-Type must be application/json")
        try:
            n = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            n = -1
        if n <= 0 or n > MAX_BODY:
            return self.err(413 if n > MAX_BODY else 400, "body missing or larger than 4 MB")
        try:
            rec = clean(json.loads(self.rfile.read(n).decode("utf-8")))
        except (ValueError, UnicodeDecodeError) as e:
            return self.err(400, str(e))
        with LOCK:
            append(rec)
        self.send_json(summary(rec), HTTPStatus.CREATED)

    def api_result_get(self, rid, qs):
        with LOCK:
            records = load_all()
        if rid:
            for r in records:
                if r["id"] == rid:
                    return self.send_json(r)
            return self.err(404, "no such result")
        if qs.get("source"):
            records = [r for r in records if r["source"] == qs["source"]]
        records.sort(key=lambda r: r["receivedAt"], reverse=True)
        try:
            limit = max(1, min(int(qs.get("limit", 50)), 500))
        except ValueError:
            limit = 50
        self.send_json({"count": len(records), "results": [summary(r) for r in records[:limit]]})

    def api_result_delete(self, rid, qs):
        with LOCK:
            records = load_all()
            keep = [r for r in records if rid and r["id"] != rid]
            if rid and len(keep) == len(records):
                return self.err(404, "no such result")
            save_all(keep)
        self.send_json({"deleted": len(records) - len(keep)})

    def api_analysis(self, qs):
        def num(k, d, lo, hi):
            try:
                return max(lo, min(int(qs.get(k, d)), hi))
            except ValueError:
                return d
        with LOCK:
            records = load_all()
        a = analyse(records, num("last", 20, 1, 500), num("top", 25, 1, 100))
        if qs.get("format") == "text":
            return self.send_text(to_prompt(a))
        self.send_json(a)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--port", type=int, default=8000)
    p.add_argument("--bind", default="127.0.0.1")
    args = p.parse_args()
    srv = ThreadingHTTPServer((args.bind, args.port), Handler)
    print(f"Study site : http://{args.bind}:{args.port}/index.html")
    print(f"Results API: http://{args.bind}:{args.port}/api/result  (data in {DATA_FILE})")
    print("Ctrl+C to stop.")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
