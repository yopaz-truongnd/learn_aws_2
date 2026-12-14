# Module 14: Luyện Đề Và Chuẩn Bị Thi (Practice & Exam Prep)

## Tổng Quan
Module này giúp bạn biến những gì học ở Module 1-13 thành khả năng đi thi. Nó gom định dạng đề, câu hỏi luyện tập, flashcard, ghi chú, bảng theo dõi kết quả và cheat sheet tuần cuối vào một chỗ, đồng thời dẫn tới phần phân tích đề thi thử và trình mô phỏng thi online.

> **⚠️ Lưu ý:** mọi câu hỏi trong repository này là **câu hỏi luyện tập tự soạn** để học. Đây **không** phải câu hỏi thi thật. Thông tin kỳ thi bên dưới lấy từ ghi chú của chính repo này, nên hãy xác nhận trên [trang thi chính thức của AWS](https://aws.amazon.com/certification/certified-solutions-architect-associate/) trước khi đăng ký.

## Mục Tiêu Học Tập
- Nắm định dạng đề SAA-C03, các domain và loại câu hỏi
- Luyện câu hỏi tình huống và học chiến thuật loại trừ
- Tìm điểm yếu và ôn tập trung để khắc phục
- Thi thử có bấm giờ và theo dõi điểm theo thời gian
- Kết thúc bằng checklist tuần cuối và kế hoạch ngày thi

---

## 1. Tổng Quan Kỳ Thi (SAA-C03)

| Mục | Chi tiết |
|-----|----------|
| **Số câu** | 65 (50 câu tính điểm + 15 câu không tính điểm, không đánh dấu) |
| **Thời gian** | 130 phút |
| **Dạng câu** | Multiple choice (chọn 1 trong 4) và multiple response (chọn 2+ trong 5+) |
| **Điểm đạt** | 720 / 1000 |
| **Hiệu lực** | 3 năm |

| Domain thi | Tỷ trọng | Module chính |
|------------|:--------:|--------------|
| 1. Design **Secure** Architectures (thiết kế kiến trúc bảo mật) | 30% | [02 IAM](../02-IAM/README.md), [07 Security](../07-Security/README.md), [06 Networking](../06-Networking/README.md) |
| 2. Design **Resilient** Architectures (thiết kế kiến trúc bền bỉ) | 26% | [08 Application Integration](../08-Application-Integration/README.md), [12 Architecture Patterns](../12-Architecture-Patterns/README.md), [05 Database](../05-Database/README.md) |
| 3. Design **High-Performing** Architectures (thiết kế kiến trúc hiệu năng cao) | 24% | [03 Compute](../03-Compute/README.md), [04 Storage](../04-Storage/README.md), [11 Analytics](../11-Analytics/README.md) |
| 4. Design **Cost-Optimized** Architectures (thiết kế kiến trúc tối ưu chi phí) | 20% | [13 Cost Optimization](../13-Cost-Optimization/README.md) |

Cách ghép module chỉ để định hướng, không phải quy tắc: phần lớn câu hỏi thật trộn dịch vụ của nhiều module.

---

## 2. Trong Thư Mục Này Có Gì

| File | Dùng để làm gì | Thời gian |
|------|----------------|-----------|
| [ULTRA-FAST-LEARN.md](ULTRA-FAST-LEARN.md) | Định dạng đề, chủ đề chính và chiến thuật trên một cheat sheet | 15 phút |
| [FAST-LEARN.md](FAST-LEARN.md) | Chiến thuật theo loại câu hỏi, cách loại trừ, kiến thức phải thuộc, checklist cuối | 30-45 phút |
| [PRACTICE-QUESTIONS.md](PRACTICE-QUESTIONS.md) | 15 câu tình huống tổng hợp kèm đáp án và giải thích | 20-30 phút |
| [FLASHCARDS.md](FLASHCARDS.md) | Ôn nhanh các dịch vụ chính và best practice | 10-15 phút |
| [STUDY-NOTES.md](STUDY-NOTES.md) | Ghi chú tổng hợp, lỗi hay mắc và cách sửa | 20 phút |
| [SERVICE-QUESTION-MAPPING.md](SERVICE-QUESTION-MAPPING.md) | Câu hỏi của module nào nói về dịch vụ AWS nào (bản nháp) | tra cứu |
| [TEST-RESULTS-TRACKER.md](TEST-RESULTS-TRACKER.md) | Mẫu ghi điểm thi thử và điểm yếu | liên tục |

Mỗi module còn có `PRACTICE-QUESTIONS.md` riêng để bạn luyện từng chủ đề.

---

## 3. Quy Trình Luyện Tập Đề Xuất

1. **Học xong các module** bạn yếu nhất trước ([Module 1-13](../README.md)).
2. **Khởi động** với [PRACTICE-QUESTIONS.md](PRACTICE-QUESTIONS.md) và file câu hỏi của từng module.
3. **Làm một đề thi thử đầy đủ có bấm giờ** (65 câu, 130 phút, không xem tài liệu). Dùng [trình mô phỏng thi online](https://chathurangavkd.github.io/AWS-Certified-Solutions-Architect-Associate-SAA-C03/simulator/) hoặc bất kỳ nguồn đề thử nào bạn thích.
4. **Xem lại mọi câu**, kể cả câu đúng nhờ đoán. Ghi ra *vì sao* từng phương án sai là sai.
5. **Ghi kết quả** vào [bảng theo dõi](TEST-RESULTS-TRACKER.md) và ghi chú domain hay dịch vụ nào làm mất điểm.
6. **Khắc phục điểm yếu** bằng FAST-LEARN của module đó và [STUDY-NOTES.md](STUDY-NOTES.md), rồi lặp lại từ bước 3.
7. **Tuần cuối:** dùng [FLASHCARDS.md](FLASHCARDS.md), tờ [ULTRA-FAST-LEARN](ULTRA-FAST-LEARN.md) và checklist trong [FAST-LEARN.md](FAST-LEARN.md).

Mốc hợp lý để coi là sẵn sàng: đạt **75-80% trở lên ở vài đề thi thử liên tiếp** trước khi đi thi thật.

---

## 4. Chiến Thuật Loại Trừ (Bản Ngắn)

1. Đọc câu hỏi **hai lần** và xác định đề thực sự muốn bạn giải quyết vấn đề gì.
2. Đánh dấu các **ràng buộc**: MOST / LEAST, chi phí, tính sẵn sàng, hiệu năng, tuân thủ, "least operational overhead" (ít công vận hành nhất).
3. Loại phương án **vi phạm ràng buộc** hoặc dùng sai dịch vụ.
4. Còn hai phương án thì ưu tiên phương án **được quản lý, đơn giản hơn, thuần AWS**, trừ khi đề nói khác.
5. Kẹt quá khoảng 2 phút thì đánh dấu (flag) và làm câu khác, sau quay lại.

Bản đầy đủ, có ví dụ và bẫy hay gặp, nằm trong [FAST-LEARN.md](FAST-LEARN.md).

---

## 5. Tài Liệu Ôn Sâu

- [Phân tích đề thi thử](../exam-reviews/START-HERE.md): ghi chép chi tiết các lần luyện đề, có bản rút gọn và bảng tra nhanh
- [Bảng theo dõi tiến độ học](../exam-reviews/STUDY-PROGRESS-TRACKER.md): theo dõi dài hạn qua nhiều lần thi
- [Hướng dẫn học](../docs/study-guides/STUDY-ROADMAP.md): lộ trình, flashcard và ghi chú học nhanh

---

## Bước Tiếp Theo
- Làm một đề thi thử có bấm giờ và ghi điểm vào [bảng theo dõi](TEST-RESULTS-TRACKER.md)
- Ôn lại module của domain điểm thấp nhất rồi thi lại
- Quay về [tổng quan khoá học](../README.md)
