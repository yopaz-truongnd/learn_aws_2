/* results-store.js — lưu kết quả làm bài ngay trong trình duyệt (localStorage) và tạo bản phân tích cho AI.
 *
 * Chạy được ở mọi nơi, kể cả GitHub Pages (không cần server). Khi trang được mở qua server.py
 * (localhost) thì kết quả còn được gửi thêm tới /api/result.
 *
 *   StudyResults.save({source, title, mode, lang, startedAt, secs, answers:[{id,module,question,options,
 *                      selected,correct,flagged,explanation}]})
 *   StudyResults.all() / remove(id) / clear() / exportJSON() / importJSON(text)
 *   StudyResults.analyse(last, top) / prompt(last, top)
 *
 * Định dạng bản ghi giống hệt server.py nên có thể dùng chung và nhập/xuất qua lại.
 */
(function (root) {
  'use strict';
  var KEY = 'saa-c03-study-results-v1';
  var MAX_RECORDS = 60;                 // giữ tối đa 60 lần làm gần nhất (localStorage chỉ ~5 MB)
  var SOURCES = ['simulator', 'quiz', 'playbook'];

  function str(v, n) { return typeof v === 'string' ? v.slice(0, n || 4000) : ''; }
  function letters(v) {
    return Array.isArray(v) ? v.filter(function (x) { return typeof x === 'string' && /^[A-Z]$/.test(x); }) : [];
  }
  function normModule(m) { return str(m, 200).replace(/^\d+[-_ ]*/, '').replace(/-/g, ' ').trim(); }
  function sameSet(a, b) {
    return a.length === b.length && a.slice().sort().join() === b.slice().sort().join();
  }
  function newId() {
    var a = new Uint8Array(6);
    (root.crypto || {}).getRandomValues ? root.crypto.getRandomValues(a) : a.forEach(function (_, i) { a[i] = Math.random() * 256; });
    return Array.prototype.map.call(a, function (b) { return ('0' + b.toString(16)).slice(-2); }).join('');
  }

  /** Giữ đúng các trường cần thiết, tính lại đúng/sai ở đây để client lỗi không làm lệch thống kê. */
  function clean(body, keepMeta) {
    if (!body || typeof body !== 'object') throw new Error('dữ liệu không hợp lệ');
    if (SOURCES.indexOf(body.source) < 0) throw new Error('source phải là ' + SOURCES.join(', '));
    if (!Array.isArray(body.answers) || !body.answers.length) throw new Error('answers rỗng');
    if (body.answers.length > 1000) throw new Error('quá nhiều câu');
    var answers = body.answers.map(function (a) {
      if (!a || typeof a !== 'object') throw new Error('câu trả lời không hợp lệ');
      var opts = {}, o = a.options && typeof a.options === 'object' ? a.options : {};
      Object.keys(o).forEach(function (k) { if (/^[A-Z]$/.test(k)) opts[k] = str(o[k], 1000); });
      var sel = letters(a.selected), cor = letters(a.correct);
      return {
        id: str(a.id, 200), module: normModule(a.module), question: str(a.question), options: opts,
        selected: sel, correct: cor, isCorrect: sel.length > 0 && sameSet(sel, cor),
        flagged: !!a.flagged, explanation: str(a.explanation, 3000)
      };
    });
    var ok = answers.filter(function (a) { return a.isCorrect; }).length;
    var rec = {
      id: newId(), receivedAt: Date.now(), source: body.source, title: str(body.title, 300),
      mode: str(body.mode, 50), lang: str(body.lang, 10),
      startedAt: typeof body.startedAt === 'number' ? body.startedAt : null,
      secs: typeof body.secs === 'number' && body.secs >= 0 ? body.secs : null,
      correct: ok, total: answers.length, answered: answers.filter(function (a) { return a.selected.length; }).length,
      pct: Math.round(100 * ok / answers.length), answers: answers
    };
    if (keepMeta) {   // khi nhập file: giữ id và thời điểm gốc để không bị trùng
      if (/^[0-9a-f]{12}$/.test(body.id || '')) rec.id = body.id;
      if (typeof body.receivedAt === 'number') rec.receivedAt = body.receivedAt;
    }
    return rec;
  }

  function all() {
    try {
      var a = JSON.parse(root.localStorage.getItem(KEY));
      return Array.isArray(a) ? a : [];
    } catch (e) { return []; }
  }
  /** Ghi danh sách; nếu đầy bộ nhớ thì bỏ bớt bản ghi cũ nhất. Trả về true nếu lưu được. */
  function persist(list) {
    list = list.slice(-MAX_RECORDS);
    for (;;) {
      try { root.localStorage.setItem(KEY, JSON.stringify(list)); return true; }
      catch (e) { if (list.length <= 1) return false; list = list.slice(1); }
    }
  }
  var isLocalServer = /^(localhost|127\.0\.0\.1|\[::1\])$/.test((root.location || {}).hostname || '');

  function save(body) {
    var rec = clean(body);
    persist(all().concat([rec]));
    if (isLocalServer && root.fetch) {   // thêm một bản lên server.py nếu đang chạy; lỗi thì bỏ qua
      try {
        root.fetch('/api/result', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
          .catch(function () { });
      } catch (e) { }
    }
    return rec;
  }
  function remove(id) { var l = all(), k = l.filter(function (r) { return r.id !== id; }); persist(k); return l.length - k.length; }
  function clear() { var n = all().length; try { root.localStorage.removeItem(KEY); } catch (e) { } return n; }

  function exportJSON() {
    return JSON.stringify({ app: 'saa-c03-study-results', version: 1, exported: new Date().toISOString(), results: all() }, null, 2);
  }
  /** Nhập file xuất ra từ exportJSON (hoặc mảng bản ghi); bỏ qua bản ghi trùng id. Trả về số bản ghi mới. */
  function importJSON(text) {
    var d = JSON.parse(text), list = Array.isArray(d) ? d : d && d.results;
    if (!Array.isArray(list)) throw new Error('file không đúng định dạng');
    var have = {}, cur = all(), added = 0;
    cur.forEach(function (r) { have[r.id] = 1; });
    list.forEach(function (r) {
      var rec = clean(r, true);
      if (!have[rec.id]) { have[rec.id] = 1; cur.push(rec); added++; }
    });
    cur.sort(function (a, b) { return a.receivedAt - b.receivedAt; });
    persist(cur);
    return added;
  }

  /* ------------------------------------------------------------------ phân tích (giống server.py) */
  function analyse(last, top) {
    var records = all().sort(function (a, b) { return a.receivedAt - b.receivedAt; }).slice(-(last || 20));
    var mods = {}, qs = {};
    records.forEach(function (r) {
      r.answers.forEach(function (a) {
        if (!a.selected.length) return;   // bỏ trống: không phải bằng chứng đúng hay sai
        var mk = a.module || '?', m = mods[mk] || (mods[mk] = { module: mk, answered: 0, correct: 0 });
        m.answered++; if (a.isCorrect) m.correct++;
        var key = a.module + '\u0000' + (a.id || a.question.slice(0, 80));
        var q = qs[key] || (qs[key] = { id: a.id, module: a.module, seen: 0, wrong: 0, lastCorrect: null, flagged: 0, latest: a });
        q.seen++; if (!a.isCorrect) q.wrong++; if (a.flagged) q.flagged++;
        q.lastCorrect = a.isCorrect; q.latest = a;
      });
    });
    var modules = Object.keys(mods).map(function (k) {
      var m = mods[k]; return { module: m.module, answered: m.answered, correct: m.correct, accuracy: Math.round(100 * m.correct / m.answered) };
    }).sort(function (a, b) { return a.accuracy - b.accuracy; });
    var weak = Object.keys(qs).map(function (k) { return qs[k]; }).filter(function (q) { return q.wrong; });
    weak.sort(function (a, b) {   // sai lặp lại trước, rồi câu hiện vẫn sai, rồi câu gặp nhiều lần
      return (b.wrong - a.wrong) || ((a.lastCorrect === true) - (b.lastCorrect === true)) || (b.seen - a.seen);
    });
    var weakOut = weak.slice(0, top || 25).map(function (q) {
      var a = q.latest;
      return { id: q.id, module: q.module, timesSeen: q.seen, timesWrong: q.wrong, stillWrong: q.lastCorrect === false,
        flagged: q.flagged > 0, question: a.question, options: a.options, yourAnswer: a.selected, correctAnswer: a.correct,
        explanation: a.explanation };
    });
    var ans = 0, ok = 0; modules.forEach(function (m) { ans += m.answered; ok += m.correct; });
    return {
      attemptsAnalysed: records.length, questionsAnswered: ans, overallAccuracy: ans ? Math.round(100 * ok / ans) : null,
      trend: records.map(function (r) { return { title: r.title, source: r.source, pct: r.pct, answered: r.answered, receivedAt: r.receivedAt }; }),
      modules: modules, weakQuestions: weakOut
    };
  }
  function p2(n) { return ('0' + n).slice(-2); }
  function prompt(last, top) {
    var a = analyse(last, top);
    if (!a.attemptsAnalysed) return 'Chưa có kết quả nào được lưu. Hãy làm một bài quiz, game hoặc giả lập thi trước.\n';
    var L = ['# Phân tích kết quả luyện thi AWS SAA-C03', '',
      'Bạn là người hướng dẫn ôn thi AWS Certified Solutions Architect Associate. Hãy đọc dữ liệu bên dưới và trả lời bằng tiếng Việt:', '',
      '1. Nhận xét ngắn về trình độ hiện tại và xu hướng.',
      '2. Chỉ ra các **kiểu nhầm lẫn** (ví dụ lẫn dịch vụ A với B), không chỉ liệt kê câu sai.',
      '3. Xếp thứ tự ưu tiên các chủ đề cần học trước và giải thích vì sao.',
      '4. Lập kế hoạch 7 ngày, mỗi buổi 15–20 phút, mỗi buổi có một mục tiêu nhỏ (người học khó tập trung).',
      '', '## Tổng quan', '',
      '- Số lần làm bài: ' + a.attemptsAnalysed + '; số câu đã trả lời: ' + a.questionsAnswered + '; độ chính xác chung: ' + a.overallAccuracy + '%',
      '', '### Các lần làm gần đây (cũ → mới)', ''];
    a.trend.forEach(function (t) {
      var d = new Date(t.receivedAt);
      L.push('- ' + p2(d.getDate()) + '/' + p2(d.getMonth() + 1) + ' ' + p2(d.getHours()) + ':' + p2(d.getMinutes()) + ' · ' + t.source +
        ' · ' + t.title + ' · ' + t.pct + '% (' + t.answered + ' câu đã trả lời)');
    });
    L.push('', '### Độ chính xác theo module (thấp → cao)', '');
    a.modules.forEach(function (m) { L.push('- ' + m.module + ': ' + m.accuracy + '% (' + m.correct + '/' + m.answered + ')'); });
    L.push('', '## Các câu sai nhiều nhất (' + a.weakQuestions.length + ' câu)', '');
    a.weakQuestions.forEach(function (q, i) {
      L.push('### ' + (i + 1) + '. [' + q.module + '] ' + q.id + ' — sai ' + q.timesWrong + '/' + q.timesSeen + ' lần' +
        (q.stillWrong ? ', hiện vẫn sai' : ', lần gần nhất đã đúng'), '', q.question, '');
      Object.keys(q.options).sort().forEach(function (k) { L.push('- ' + k + '. ' + q.options[k]); });
      L.push('', 'Bạn chọn: ' + (q.yourAnswer.join(', ') || '(bỏ trống)') + ' · Đáp án đúng: ' + q.correctAnswer.join(', '));
      if (q.explanation) L.push('', 'Giải thích: ' + q.explanation.replace(/\n/g, ' ').slice(0, 600));
      L.push('');
    });
    return L.join('\n');
  }

  root.StudyResults = { save: save, all: all, remove: remove, clear: clear, exportJSON: exportJSON, importJSON: importJSON,
    analyse: analyse, prompt: prompt, KEY: KEY };
})(typeof window !== 'undefined' ? window : this);
