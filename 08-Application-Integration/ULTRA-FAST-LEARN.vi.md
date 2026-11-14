# 08: Tích Hợp Ứng Dụng (Application Integration) - Tóm tắt Siêu Tốc 🚀

## Dịch vụ Hàng đợi Amazon SQS (Simple Queue Service)

### Kiến thức Cốt lõi về SQS
- Hàng đợi tin nhắn (**Message Queue**) phân tán giúp tách rời (**Decoupling**) các thành phần trong kiến trúc microservices.
- Thông lượng và số lượng tin nhắn là **không giới hạn**.
- **Thời gian lưu giữ tin nhắn (Retention Period)**: Từ 1 phút đến 14 ngày (Mặc định là 4 ngày).
- Độ trễ cực thấp: **< 10 ms**.
- **Kích thước tối đa của 1 tin nhắn**: 256 KB (Nếu muốn gửi file lớn hơn, dùng thư viện *Amazon SQS Extended Client* kết hợp lưu payload lên Amazon S3).

### Phân loại Hàng đợi SQS
| Tính năng | Standard Queue (Tiêu chuẩn) | FIFO Queue (Vào trước ra trước) |
|---|---|---|
| **Thông lượng (Throughput)** | Không giới hạn | 300 msg/giây (hoặc 3,000 msg/giây nếu dùng cơ chế batching) |
| **Thứ tự tin nhắn (Ordering)** | Best-effort (Có thể không đúng thứ tự tuyệt đối) | Đảm bảo thứ tự nghiêm ngặt (Strict Order) |
| **Cơ chế phân phát (Delivery)** | Ít nhất một lần (At-least-once, có thể bị trùng lặp) | Đúng một lần duy nhất (Exactly-once, tự động khử trùng) |
| **Quy ước đặt tên** | Tùy ý | Bắt buộc phải kết thúc bằng hậu tố `.fifo` |

### Các Tính năng Quan Trọng của SQS
- **Visibility Timeout (Thời gian ẩn tin nhắn)**: Mặc định là 30 giây (tối đa 12 giờ). Khi một worker nhận tin nhắn, tin nhắn đó tạm thời bị ẩn đi để worker khác không xử lý trùng. Nếu worker xử lý quá lâu, phải gọi API `ChangeMessageVisibility` để gia hạn, nếu không tin nhắn sẽ hiện lại và bị worker khác xử lý lại.
- **Long Polling (Thăm dò chờ đợi)**: Cho phép consumer đợi tin nhắn từ 1 đến 20 giây trước khi trả về kết quả rỗng (so với Short Polling trả về ngay lập tức). Giúp giảm tối đa số lượng request rỗng và tiết kiệm chi phí.
- **Dead Letter Queue (DLQ)**: Hàng đợi chứa các tin nhắn lỗi (không thể xử lý thành công sau một số lần thử lại tối đa - `maxReceiveCount`) để phục vụ gỡ lỗi và phân tích.
- **Delay Queue / Message Delay**: Trì hoãn việc phân phát tin nhắn mới đến từ 0 đến 15 phút.

---

## Dịch vụ Thông Báo Amazon SNS (Simple Notification Service)

### Kiến thức Cốt lõi về SNS
- Mô hình xuất bản/đăng ký (**Pub/Sub - Publish/Subscribe**).
- **1 Topic (Chủ đề)** $\rightarrow$ **Nhiều Subscribers (Người nhận)**.
- Cơ chế **Đẩy tin nhắn (Push-based)** theo thời gian thực tới các thuê bao (khác với SQS hoạt động theo cơ chế Pull).
- Hỗ trợ tối đa **100,000 Topics** trên mỗi tài khoản AWS.

### Các loại Thuê bao nhận tin (Subscribers) của SNS
- Amazon SQS Queues
- AWS Lambda Functions
- Webhooks qua HTTP/HTTPS
- Email / Email-JSON
- Tin nhắn SMS
- Mobile Push Notifications (APNs, FCM)
- Kinesis Data Firehose

### Tính năng Nổi bật của SNS
- **Mô hình Fan-out (Xòe quạt)**: 1 tin nhắn đẩy vào SNS Topic sẽ được sao chép và chuyển tiếp đồng thời tới hàng loạt hàng đợi SQS khác nhau để nhiều hệ thống cùng xử lý song song.
- **Message Filtering**: Cho phép từng subscriber tự lọc các tin nhắn cần nhận dựa trên các thuộc tính của tin nhắn (Message Attributes) mà không cần code logic lọc.
- **FIFO Topics**: Đảm bảo thứ tự tin nhắn và loại bỏ trùng lặp khi kết nối với SQS FIFO Queues.

---

## Mô Hình Kiến Trúc Fan-Out (SNS + SQS)
```
Ứng dụng (Publisher) 
      ↓
  SNS Topic 
   ├──→ SQS Queue 1 (Đội ngũ Thanh toán)
   ├──→ SQS Queue 2 (Đội ngũ Vận chuyển)
   └──→ AWS Lambda (Gửi Email thông báo tức thì)
```
- **Ca sử dụng**: Khi một sự kiện nghiệp vụ xảy ra (ví dụ: khách đặt đơn hàng) và nhiều hệ thống độc lập cần nhận cùng một thông điệp để xử lý song song.
- **Lợi ích**: Tách rời hoàn toàn các service, xử lý bất đồng bộ, chịu lỗi độc lập.

---

## Amazon EventBridge (Trước đây là CloudWatch Events)

### Kiến thức Cốt lõi về EventBridge
- Dịch vụ **Bus sự kiện Serverless (Serverless Event Bus)** giúp xây dựng kiến trúc hướng sự kiện (Event-Driven Architecture).
- Đón nhận sự kiện từ các dịch vụ AWS, ứng dụng SaaS bên thứ ba (Zendesk, Datadog, Shopify), hoặc các custom app.
- Lập lịch tự động thông qua biểu thức **Cron hoặc Rate Expressions**.
- **Rules & Event Patterns**: So khớp nội dung sự kiện theo định dạng JSON để định tuyến tới đích.

### Thành phần của EventBridge
- **Event Bus**: Default Event Bus (sự kiện từ AWS services), Partner Event Bus (từ đối tác SaaS), và Custom Event Bus (do bạn tự tạo).
- **Rules**: Bộ quy tắc lọc sự kiện.
- **Targets**: Hơn 20+ dịch vụ đích (Lambda, SQS, SNS, Step Functions, Kinesis...).
- **Schema Registry**: Tự động suy luận và lưu trữ cấu trúc schema của các sự kiện.

---

## AWS Step Functions

### Kiến thức Cốt lõi về Step Functions
- Dịch vụ điều phối luồng công việc phân tán (**Workflow Orchestration**) theo mô hình máy trạng thái (**State Machines**).
- Giao diện trực quan (Visual Workflow Editor), serverless, không cần quản lý máy chủ.
- Điều phối các tác vụ phức tạp liên kết: **AWS Lambda, Amazon ECS/Fargate, DynamoDB, SNS, SQS...**

### Phân loại Workflows trong Step Functions
- **Standard Workflows**:
  - Thời gian chạy tối đa lên tới **1 năm**.
  - Đảm bảo thực thi **đúng một lần (Exactly-once execution)**.
  - Lưu giữ lịch sử thực thi và trạng thái từng bước đầy đủ. Phù hợp cho quy trình nghiệp vụ dài, quan trọng (xử lý đơn hàng, thanh toán).
- **Express Workflows**:
  - Thời gian chạy tối đa **5 phút**.
  - Cơ chế **ít nhất một lần (At-least-once execution)**.
  - Tối ưu hóa cho các tác vụ khối lượng lớn, tần suất cao (IoT data ingestion, streaming, xử lý dữ liệu vi mô).

### Các Trạng Thái Thường Gặp (States)
- **Task**: Thực hiện một công việc (gọi Lambda, chạy container).
- **Choice**: Rẽ nhánh điều kiện logic (if-else).
- **Parallel**: Thực thi nhiều nhánh công việc song song cùng lúc.
- **Wait**: Tạm dừng luồng công việc trong một khoảng thời gian nhất định.
- **Map**: Lặp qua danh sách các phần tử dữ liệu để xử lý song song.
- **Succeed / Fail**: Trạng thái kết thúc thành công hoặc báo lỗi dừng luồng.

---

## Các Dịch vụ Tích hợp & Trung gian Khác

### Amazon MQ
- Dịch vụ quản lý Message Broker mã nguồn mở tương thích với các giao thức nhắn tin tiêu chuẩn công nghiệp (**JMS, AMQP, MQTT, STOMP, OpenWire**).
- Hỗ trợ các engine: **Apache ActiveMQ** và **RabbitMQ**.
- **Ca sử dụng**: Di chuyển (Lift-and-Shift) các ứng dụng doanh nghiệp truyền thống đang dùng broker on-premises lên AWS mà không cần viết lại mã nguồn.
- Nếu xây dựng ứng dụng đám mây mới hoàn toàn $\rightarrow$ Ưu tiên chọn **SQS/SNS**.

### AWS AppSync
- Dịch vụ **GraphQL API** được quản lý hoàn toàn.
- Cung cấp tính năng đồng bộ dữ liệu thời gian thực (Real-time data sync qua WebSocket) và hỗ trợ truy cập ngoại tuyến (Offline programming).
- Nguồn dữ liệu kết nối: DynamoDB, Lambda, Aurora, OpenSearch.

### Amazon AppFlow
- Dịch vụ tích hợp dữ liệu không cần viết code (No-Code Integration) giữa các ứng dụng **SaaS (Salesforce, SAP, ServiceNow, Slack, Google Analytics)** và các dịch vụ lưu trữ AWS (**Amazon S3, Amazon Redshift**).

---

## Họ Dịch vụ Truyền Dữ liệu Amazon Kinesis

### Kinesis Data Streams (KDS)
- Truyền phát dữ liệu theo **thời gian thực (Real-time)** ở quy mô lớn.
- Dữ liệu được tổ chức theo các **Shards**: Mỗi shard cung cấp tốc độ ghi 1 MB/giây (hoặc 1,000 records/giây) và tốc độ đọc 2 MB/giây.
- Thời gian lưu giữ dữ liệu: từ **1 đến 365 ngày**.
- Hỗ trợ **nhiều ứng dụng tiêu thụ (Multiple Consumers)** cùng đọc lại một dòng dữ liệu độc lập.

### Kinesis Data Firehose
- Tự động nạp dữ liệu truyền phát vào các đích lưu trữ (**Amazon S3, Amazon Redshift, OpenSearch Service, Splunk, HTTP Endpoints**).
- Cơ chế **Gần thời gian thực (Near real-time)** với độ trễ đệm tối thiểu 60 giây (hoặc đạt ngưỡng dung lượng buffer).
- Tự động mở rộng quy mô, không cần quản lý Shards.
- Hỗ trợ biến đổi định dạng dữ liệu (Transform) thông qua AWS Lambda trước khi ghi vào kho.

### So sánh Kinesis Data Streams vs Amazon SQS
| Tiêu chí | Amazon Kinesis Data Streams | Amazon SQS |
|---|---|---|
| **Mục đích** | Dòng dữ liệu thời gian thực, phân tích liên tục | Hàng đợi tin nhắn phân tán, tách rời hệ thống |
| **Thời gian lưu** | 1 đến 365 ngày | 1 đến 14 ngày |
| **Số lượng Consumer** | Nhiều consumer cùng đọc lại dữ liệu trên stream | Mỗi tin nhắn được tiêu thụ và xóa bởi 1 consumer |
| **Thứ tự dữ liệu** | Đảm bảo thứ tự theo từng Shard | Đảm bảo thứ tự với FIFO Queue |
| **Quản trị dung lượng**| Quản lý theo số lượng Shards (hoặc On-Demand)| Tự động hoàn toàn, không giới hạn |
