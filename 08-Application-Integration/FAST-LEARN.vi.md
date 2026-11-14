# ⚡ Học Nhanh - Tích Hợp Ứng Dụng (Application Integration)

> **Thời gian hoàn thành**: 45-60 phút | **Trọng số bài thi**: ~10-15%

## 🎯 Các Khái Niệm Bắt Buộc Phải Biết (5 Phút)

### Bộ Lựa Chọn Dịch Vụ Tích Hợp (SSKE-AS)
```
HÀNG ĐỢI TIN NHẮN (MESSAGE QUEUE)? → Amazon SQS (Simple Queue Service)
MÔ HÌNH XUẤT BẢN / ĐĂNG KÝ (PUB/SUB)? → Amazon SNS (Simple Notification Service)
BUS ĐIỀU PHỐI SỰ KIỆN (EVENT BUS)? → Amazon EventBridge
ĐIỀU PHỐI LUỒNG CÔNG VIỆC (ORCHESTRATION)? → AWS Step Functions
CỔNG KẾT NỐI API (API GATEWAY)? → Amazon API Gateway
TRUYỀN PHÁT DỮ LIỆU LIÊN TỤC (STREAMING)? → Amazon Kinesis
LUỒNG NGHIỆP VỤ CŨ (LEGACY WORKFLOW)? → AWS SWF (Dịch vụ cũ, nên dùng Step Functions)
```

**Mẹo ghi nhớ**: *"SQS Sends, SNS Notifies, Kinesis Streams, EventBridge Acts, Step functions Sequence"*

---

## 📊 Bảng Tra Cứu Nhanh

### So sánh SQS vs SNS vs EventBridge
| Đặc điểm | Amazon SQS | Amazon SNS | Amazon EventBridge |
|---|---|---|---|
| **Cơ chế hoạt động**| Hàng đợi (Pull - Worker chủ động lấy) | Pub/Sub (Push - Tự động đẩy tin) | Event Bus (Lọc & định tuyến sự kiện) |
| **Mô hình kết nối** | Điểm - Điểm (Point-to-point) | Xòe quạt 1-nhiều (Fan-out) | Định tuyến sự kiện đa nguồn đa đích |
| **Lưu giữ tin nhắn**| Có (từ 4 đến 14 ngày) | Không (chuyển tiếp ngay lập tức) | Không (ngoại trừ bật Archive) |
| **Phía nhận tin** | Consumer gửi request poll tin | Thuê bao (Subscribers) nhận push | Event Rules so khớp và đẩy tới Targets |
| **Ca sử dụng chính** | Tách rời các tầng ứng dụng (Decouple) | Gửi thông báo, cảnh báo, Fan-out | Kiến trúc hướng sự kiện (Event-driven) |
| **Kích thước tối đa**| 256 KB | 256 KB | 256 KB |

### So sánh Hàng đợi SQS Standard vs FIFO
| Tính năng | SQS Standard (Tiêu chuẩn) | SQS FIFO (Vào trước ra trước) |
|---|---|---|
| **Thứ tự tin nhắn** | Nỗ lực tối đa (Best-effort, có thể lệch) | Đảm bảo thứ tự tuyệt đối 100% |
| **Trùng lặp tin nhắn** | Có thể bị trùng (At-least-once) | Đảm bảo duy nhất 1 lần (Exactly-once) |
| **Thông lượng (Throughput)**| **Không giới hạn** | 300 msg/giây (hoặc 3,000 msg/giây khi gửi theo batch) |
| **Ca sử dụng** | Xử lý khối lượng lớn, không quan tâm thứ tự | Đơn hàng, giao dịch tài chính, đăng ký vé |
| **Quy ước đặt tên** | Đặt tên tùy ý | Bắt buộc phải có đuôi `.fifo` |

**Mẹo nhớ**: *"FIFO = First In First Out, có thứ tự, không trùng, nhưng thông lượng bị giới hạn hơn Standard"*

---

## 🔥 Các Chủ Đề Nóng Thường Gặp Trong Đề Thi

### 1. Chi Tiết Chuyên Sâu về Amazon SQS
```
CÁC THÔNG SỐ VÀ CƠ CHẾ CỐT LÕI:
├── Visibility Timeout (Thời gian ẩn tin nhắn: mặc định 30s, tối đa 12h)
│   └── Tin nhắn tạm thời vô hình với các worker khác sau khi đã được 1 worker nhận.
├── Message Retention (Thời gian lưu trữ: mặc định 4 ngày, tối đa 14 ngày)
│   └── Thời gian tin nhắn tồn tại trong queue trước khi bị AWS tự động xóa.
├── Long Polling (Thời gian chờ nhận tin: 1 đến 20 giây)
│   └── Consumer đợi cho đến khi có tin nhắn mới phản hồi (Khuyến nghị dùng để tiết kiệm chi phí).
├── Short Polling (Mặc định: 0 giây)
│   └── Trả về kết quả ngay lập tức (dễ nhận về kết quả rỗng và tốn phí API).
└── Dead Letter Queue - DLQ (Hàng đợi tin nhắn chết)
    └── Tự động cô lập các tin nhắn bị lỗi sau maxReceiveCount lần thử lại thất bại.

CÁC GIỚI HẠN QUAN TRỌNG:
├── Kích thước tin nhắn: tối đa 256 KB (Payload lớn hơn lưu trên S3 qua Extended Client).
├── Thời gian giữ tin tối đa: 14 ngày.
├── Visibility timeout tối đa: 12 giờ.
└── Message Delay: hoãn phân phát tin nhắn từ 0 đến 15 phút (900 giây).
```

**Mô hình thiết kế chuẩn**: Producer $\rightarrow$ SQS Queue $\rightarrow$ EC2 Worker Auto Scaling Group (Mở rộng quy mô dựa trên chỉ số độ sâu hàng đợi `ApproximateNumberOfMessagesVisible`).

---

### 2. Các Đặc Điểm của Amazon SNS
```
CÁC LOẠI THUÊ BAO ĐĂNG KÝ (SUBSCRIBERS):
├── HTTP / HTTPS Webhooks
├── Email / Email-JSON
├── Tin nhắn SMS
├── Hàng đợi Amazon SQS
├── Hàm AWS Lambda
├── Thông báo đẩy di động (APNs, FCM)
└── Kinesis Data Firehose

CÁC TÍNH NĂNG NỔI BẬT:
├── Message Filtering: Subscriber chỉ nhận tin khi khớp với thuộc tính tin nhắn.
├── FIFO Topics: Giữ đúng thứ tự và khử trùng lặp (khi đi kèm với SQS FIFO).
├── Mã hóa tại chỗ (Encryption at rest với AWS KMS).
└── Hỗ trợ Access Policies (Cho phép các dịch vụ AWS như S3, CloudWatch publish tin).
```

---

### 3. Mô Hình Kiến Trúc Xòe Quạt (SNS + SQS Fan-Out Pattern)
```
                  [Publisher: Web App / S3 Upload]
                                 │
                          [SNS Topic]
               ──────────────────┴──────────────────
               │                  │                │
        [SQS Queue 1]      [SQS Queue 2]     [SQS Queue 3]
       (Xử lý đơn hàng)    (Gửi hóa đơn)     (Cập nhật kho)
               │                  │                │
          [EC2 Workers]      [AWS Lambda]       [App ECS]

LỢI ÍCH VÀ ĐẶC ĐIỂM:
✅ Hoàn toàn tách rời (Decoupled) giữa nơi phát và nơi nhận.
✅ Không bao giờ mất dữ liệu: Nếu một worker gặp sự cố, tin nhắn vẫn an toàn trong queue tương ứng.
✅ Xử lý song song bất đồng bộ với tốc độ độc lập cho từng nghiệp vụ.
✅ Dễ dàng cắm thêm các subscriber mới trong tương lai mà không sửa đổi ứng dụng gốc.
```

---

### 4. Họ Dịch Vụ Amazon Kinesis
| Dịch vụ | Mục đích chính | Ca sử dụng tiêu biểu | Thời gian lưu dữ liệu |
|---|---|---|---|
| **Kinesis Data Streams** | Nhận và xử lý dòng dữ liệu thời gian thực | Phân tích clickstream, logs thời gian thực | 1 đến 365 ngày |
| **Kinesis Data Firehose** | Nạp luồng dữ liệu vào kho lưu trữ đích | Chuyển đổi và nạp thẳng vào S3, Redshift, OpenSearch | Không lưu trữ (gần thời gian thực, đệm tối đa 60-900s) |
| **Kinesis Data Analytics** | Chạy truy vấn SQL trên dòng dữ liệu | Tính toán trung bình, phát hiện bất thường tức thì | Không áp dụng (xử lý trên luồng) |
| **Kinesis Video Streams** | Tiếp nhận dòng video trực tiếp | Camera an ninh, phân tích thị giác máy tính | Tùy chọn lưu trữ |

---

## 💡 Các Tình Huống Kinh Điển Trong Đề Thi (Common Scenarios)

### Tình huống 1: Tách rời tầng Web và tầng Xử lý nghiệp vụ backend
**Câu hỏi**: Tầng giao diện web nhận request từ người dùng và chuyển việc nặng cho tầng backend xử lý. Cần đảm bảo hệ thống không bị sập khi tải đột biến.  
**✅ ĐÁP ÁN ĐÚNG**: Đặt một **hàng đợi Amazon SQS** nằm giữa tầng Web và tầng Backend.

### Tình huống 2: Phân phát cùng 1 sự kiện tới nhiều hệ thống độc lập
**Câu hỏi**: Mỗi khi có một đơn hàng mới được tạo, cần kích hoạt 3 hệ thống khác nhau (xử lý thanh toán, trừ hàng tồn kho, gửi thông báo).  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **SNS Topic kết hợp Fan-out tới 3 hàng đợi SQS** độc lập của từng hệ thống.

### Tình huống 3: Yêu cầu xử lý giao dịch đúng trình tự thời gian
**Câu hỏi**: Các giao dịch khớp lệnh tài chính hoặc đơn đặt chỗ bắt buộc phải được xử lý theo đúng thứ tự thời gian người dùng gửi lên.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **SQS FIFO Queue** (thay vì SQS Standard Queue).

### Tình huống 4: Ứng dụng nhận 10,000 yêu cầu trong 1 phút nhưng backend chỉ xử lý từ từ trong 1 giờ
**Câu hỏi**: Cần làm phẳng đỉnh tải (Load Leveling) để backend không bị quá tải sập nguồn.  
**✅ ĐÁP ÁN ĐÚNG**: Đưa toàn bộ request vào **Amazon SQS Standard Queue**, sau đó cho backend pull tin nhắn theo tốc độ xử lý phù hợp của nó.

### Tình huống 5: Xử lý hàng triệu bản ghi log mỗi giây theo thời gian thực
**Câu hỏi**: Cần thu thập và phân tích tức thì luồng logs khổng lồ phát sinh từ hàng trăm máy chủ.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **Amazon Kinesis Data Streams**.

### Tình huống 6: Điều phối quy trình đa bước phức tạp có xử lý lỗi và thử lại
**Câu hỏi**: Quy trình xử lý đơn hàng gồm 5 bước: Kiểm tra thẻ $\rightarrow$ Đóng gói $\rightarrow$ Vận chuyển $\rightarrow$ Gửi email. Nếu bước 2 lỗi thì phải rollback bước 1.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **AWS Step Functions** để điều phối máy trạng thái (State Machine).

### Tình huống 7: Định tuyến các sự kiện trạng thái AWS tới nhiều đích xử lý
**Câu hỏi**: Khi một EC2 instance chuyển sang trạng thái Stopped, cần kích hoạt Lambda function kiểm tra và gửi cảnh báo.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **Amazon EventBridge** với Event Pattern khớp sự kiện EC2 State Change.

---

## 🎓 Kiến Thức Bổ Sung Tốc Hành

### Amazon API Gateway - Các Điểm Cốt Lõi
- **Phân loại**:
  - **REST API**: Đầy đủ tính năng nâng cao (Caching, Request Transformation, API Keys).
  - **HTTP API**: Đơn giản hơn, độ trễ thấp hơn, chi phí rẻ hơn ~70% so với REST API.
  - **WebSocket API**: Kết nối hai chiều liên tục theo thời gian thực (Chat, Dashboard).
- **Cơ chế bảo vệ và giới hạn**: Hỗ trợ Throttling (Rate limiting theo số lượng request/giây) và Burst limit để chống quá tải cho backend.
- **Tích hợp mạng nội bộ**: Sử dụng **VPC Link** để gọi an toàn vào các tài nguyên riêng tư nằm sau NLB hoặc ALB trong VPC.

### Amazon MQ
- Hỗ trợ các engine chuẩn: **Apache ActiveMQ** và **RabbitMQ**.
- Hỗ trợ đầy đủ các giao thức kinh điển: **JMS, AMQP, MQTT, STOMP, OpenWire**.
- **Khi nào chọn Amazon MQ trong đề thi?**: Khi đề bài nhắc đến việc **di chuyển (migrate/lift-and-shift)** các ứng dụng cũ đang dùng ActiveMQ/RabbitMQ hoặc yêu cầu bắt buộc phải hỗ trợ giao thức JMS/AMQP mà không muốn viết lại mã nguồn sang API của SQS/SNS.

---

## 🚀 Ôn Tập Nhanh Trong 5 Phút (Quick Review)

### Cây Quyết Định Lựa Chọn Dịch Vụ Tích Hợp
```
1. Bạn cần mô hình truyền thông điệp nào?
   - Hàng đợi (Pull / 1-to-1) → Chọn Amazon SQS.
   - Xuất bản / Đăng ký (Push / 1-to-many) → Chọn Amazon SNS.
   - Định tuyến sự kiện theo mẫu JSON → Chọn Amazon EventBridge.
   - Điều phối quy trình luồng công việc nhiều bước → Chọn AWS Step Functions.
   - Luồng dữ liệu streaming thời gian thực quy mô lớn → Chọn Amazon Kinesis.
   - Giao thức nhắn tin chuẩn công nghiệp (JMS/AMQP) → Chọn Amazon MQ.

2. Đối với Hàng đợi SQS, có cần bảo đảm thứ tự nghiêm ngặt không?
   - CÓ → Chọn SQS FIFO Queue (kết thúc bằng .fifo).
   - KHÔNG (Cần thông lượng tối đa không giới hạn) → Chọn SQS Standard Queue.

3. Đối với luồng dữ liệu Kinesis:
   - Cần xử lý tùy biến và lưu trữ lâu dài → Kinesis Data Streams.
   - Cần nạp thẳng dữ liệu vào S3/Redshift/OpenSearch tự động → Kinesis Data Firehose.
   - Cần phân tích SQL trực tiếp trên dòng dữ liệu → Kinesis Data Analytics.
```

---

## 🎯 Kiểm Tra Nhanh Trước Khi Làm Đề

1. Kích thước tối đa của một tin nhắn SQS là bao nhiêu? ➜ **256 KB**
2. Thời gian lưu giữ tin nhắn tối đa trong SQS là bao lâu? ➜ **14 ngày** (mặc định 4 ngày)
3. Tính năng nào giúp SQS đảm bảo thứ tự tin nhắn vào trước ra trước? ➜ **SQS FIFO Queue**
4. SNS phân phát tin nhắn theo cơ chế Pull hay Push? ➜ **Push (Đẩy tin tự động)**
5. Mô hình kết hợp nào cho phép 1 tin nhắn gửi tới nhiều hàng đợi SQS cùng lúc? ➜ **SNS + SQS Fan-Out Pattern**
6. Dịch vụ Kinesis nào giúp tự động nạp luồng dữ liệu vào S3 mà không cần quản lý shard? ➜ **Kinesis Data Firehose**
7. Thời gian tối đa cho Visibility Timeout của SQS là bao lâu? ➜ **12 giờ**
8. Dịch vụ nào tốt nhất để xây dựng quy trình nghiệp vụ nhiều bước có xử lý lỗi và rẽ nhánh? ➜ **AWS Step Functions**
