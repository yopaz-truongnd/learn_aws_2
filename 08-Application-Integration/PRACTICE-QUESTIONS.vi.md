# Dịch vụ Tích Hợp Ứng Dụng (Application Integration) - Câu hỏi luyện tập (Practice Questions)

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi luyện tập nguyên bản** được biên soạn cho mục đích học tập dựa trên tài liệu chính thức của AWS. Đây **KHÔNG PHẢI là đề thi thật** trích xuất từ kỳ thi chứng chỉ AWS.

## Câu hỏi Chuẩn Đề thi (SAA-C03)

---

### Câu hỏi 1
Một kiến trúc microservices cần cơ chế giao tiếp bất đồng bộ, trong đó một thông điệp được phát ra phải được xử lý độc lập bởi nhiều dịch vụ khác nhau cùng lúc. Dịch vụ AWS nào là THÍCH HỢP NHẤT?

A. Amazon SQS Standard Queue  
B. Amazon SNS  
C. Amazon Kinesis Data Streams  
D. AWS Step Functions  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon SNS (Simple Notification Service)** hoạt động theo mô hình Xuất bản / Đăng ký (**Pub/Sub**):
  - Khi một thông điệp được đẩy vào 1 Topic duy nhất $\rightarrow$ Tất cả các thuê bao (subscribers) đăng ký nhận tin đều sẽ nhận được một bản sao của thông điệp đó.
  - Hoạt động theo cơ chế **Đẩy tin (Push-based delivery)** chủ động tới các consumer.
  - Là thành phần cốt lõi để xây dựng mô hình xòe quạt (**Fan-out pattern**).
- Amazon SQS hoạt động theo mô hình hàng đợi 1-1 (khi 1 worker nhận và xóa tin nhắn, các worker khác sẽ không nhận được tin nhắn đó nữa).

**So sánh SNS vs SQS**:

| Đặc điểm | Amazon SNS | Amazon SQS |
|---|---|---|
| **Mô hình** | Pub/Sub (1-nhiều) | Hàng đợi Queue (1-1) |
| **Cơ chế phân phát** | Đẩy tin tự động (Push) | Kéo tin chủ động (Pull) |
| **Bên nhận tin** | Nhiều subscribers cùng lúc (Fan-out) | Chỉ 1 consumer xử lý mỗi tin |
| **Lưu giữ tin nhắn** | Không lưu trữ (chuyển tiếp ngay) | Lưu trữ tối đa lên đến 14 ngày |
| **Ca sử dụng** | Thông báo sự kiện, Fan-out | Tách rời hệ thống (Decouple), đệm tải |

**Tài liệu tham khảo:** Amazon SNS, Pub/Sub Messaging, Fan-out Pattern
</details>

---

### Câu hỏi 2
Một ứng dụng cần tách rời (decouple) các thành phần xử lý với khả năng đệm dữ liệu (buffering). Các thông điệp bắt buộc phải được xử lý **đúng một lần duy nhất (exactly-once)** và theo **đúng thứ tự thời gian nghiêm ngặt (strict order)**. Nên sử dụng dịch vụ nào?

A. Amazon SQS Standard Queue  
B. Amazon SQS FIFO Queue  
C. Amazon SNS  
D. Amazon Kinesis Data Streams  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon SQS FIFO Queue** đảm bảo:
  - Thông điệp được xử lý theo đúng nguyên tắc Vào trước - Ra trước (First-In-First-Out).
  - Đảm bảo xử lý đúng một lần (Exactly-once delivery) thông qua cơ chế tự động khử trùng lặp (Content-based deduplication trong cửa sổ 5 phút).
  - Hỗ trợ **Message Groups** để nhóm các giao dịch liên quan và xử lý song song nhiều nhóm mà vẫn giữ đúng thứ tự nội tại của từng nhóm.
  - Tên hàng đợi bắt buộc phải có hậu tố `.fifo`.
- SQS Standard Queue chỉ đảm bảo thứ tự nỗ lực tối đa (Best-effort ordering) và có thể phát tin nhắn nhiều hơn 1 lần (At-least-once).

**Tài liệu tham khảo:** Amazon SQS FIFO, Exactly-Once Processing, Message Ordering
</details>

---

### Câu hỏi 3
Một ứng dụng serverless cần tiếp nhận và xử lý dòng dữ liệu truyền phát theo thời gian thực (real-time streaming data) từ hàng nghìn thiết bị cảm biến IoT, với tần suất mỗi thiết bị gửi dữ liệu 1 lần mỗi giây. Dịch vụ nào là PHÙ HỢP NHẤT?

A. Amazon SQS  
B. Amazon SNS  
C. Amazon Kinesis Data Streams  
D. Amazon MQ  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Amazon Kinesis Data Streams (KDS)** được thiết kế chuyên biệt để nạp và xử lý các dòng dữ liệu streaming quy mô khổng lồ theo thời gian thực (độ trễ dưới 1 giây).
- Khả năng mở rộng thông lượng linh hoạt thông qua số lượng **Shards** (mỗi Shard hỗ trợ ghi 1 MB/s hoặc 1,000 records/s, và đọc 2 MB/s).
- Cho phép **nhiều consumer độc lập** (Lambda, Kinesis Data Analytics, ứng dụng chạy trên EC2/ECS) cùng đọc và xử lý đồng thời trên một dòng dữ liệu mà không làm mất dữ liệu của nhau.
- Dữ liệu được lưu trữ có thể phát lại (Replay) từ 24 giờ đến 365 ngày.

**Tài liệu tham khảo:** Amazon Kinesis Data Streams, Real-Time Streaming, IoT Data Ingestion
</details>

---

### Câu hỏi 4
Một công ty muốn triển khai kiến trúc trong đó một thông điệp gửi tới Amazon SNS Topic sẽ tự động kích hoạt và đưa tin nhắn vào nhiều hàng đợi Amazon SQS khác nhau của các dịch vụ backend độc lập. Kiến trúc này được gọi là gì?

A. SQS Message Chaining  
B. SNS to SQS Fan-out  
C. Kinesis Fan-out  
D. EventBridge Routing  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Mô hình SNS to SQS Fan-out (Kiến trúc Xòe quạt)** là mẫu thiết kế kinh điển trên AWS:
  - Khi một sự kiện xảy ra (ví dụ đơn hàng được tạo), sự kiện được gửi tới 1 SNS Topic chung.
  - SNS Topic tự động sao chép và phân phát thông điệp đó vào từng hàng đợi SQS riêng biệt của các service backend (Đội kho, Đội thanh toán, Đội giao hàng).
  - **Lợi ích**: Hoàn toàn tách rời các dịch vụ, đảm bảo tin nhắn không bị mất khi một service bị sập (nhờ tính bền vững của SQS), và mỗi service có thể tự do mở rộng quy mô theo tốc độ xử lý riêng của mình.

**Tài liệu tham khảo:** SNS to SQS Fan-out, Asynchronous Processing, Decoupling Patterns
</details>

---

### Câu hỏi 5
Một luồng công việc serverless cần điều phối nhiều hàm AWS Lambda với logic rẽ nhánh có điều kiện (conditional logic), thực thi song song nhiều nhánh công việc, và tự động xử lý lỗi/thử lại (retries & catch). Dịch vụ nào nên được sử dụng?

A. Amazon SQS kết hợp nhiều hàng đợi  
B. Amazon SNS kết hợp lọc tin nhắn  
C. AWS Step Functions  
D. Amazon EventBridge  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **AWS Step Functions** là dịch vụ điều phối luồng công việc serverless (State Machine Orchestrator):
  - Cung cấp giao diện thiết kế luồng trực quan (Visual Workflow).
  - Hỗ trợ các trạng thái phong phú: **Task** (thực thi Lambda/Container), **Choice** (rẽ nhánh if/else), **Parallel** (chạy song song), **Wait** (chờ đợi), **Map** (vòng lặp).
  - Tích hợp sẵn cơ chế xử lý ngoại lệ mạnh mẽ: Tự động thử lại với Exponential Backoff (`Retry`) và bắt lỗi chuyển hướng (`Catch`).
  - **Standard Workflows** có thể chạy tối đa 1 năm và đảm bảo thực thi đúng 1 lần (Exactly-once).

**Tài liệu tham khảo:** AWS Step Functions, Serverless Orchestration, Workflow Management
</details>

---

### Câu hỏi 6
Một ứng dụng cần liên tục nạp các dòng dữ liệu streaming vào các đích lưu trữ gồm Amazon S3, Amazon Redshift, và Amazon OpenSearch Service với yêu cầu viết ít mã nguồn nhất (minimal code). Dịch vụ nào là PHÙ HỢP NHẤT?

A. Amazon Kinesis Data Streams với ứng dụng consumer tự viết  
B. Amazon Kinesis Data Firehose  
C. AWS Lambda được kích hoạt bởi Kinesis  
D. Amazon SQS kết hợp các worker tiêu thụ  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon Kinesis Data Firehose** là dịch vụ ETL nạp luồng dữ liệu được AWS quản lý hoàn toàn (Fully Managed):
  - Không cần viết code quản trị consumer hay tính toán số lượng shard (tự động co giãn theo dung lượng dữ liệu).
  - Hỗ trợ tích hợp sẵn (built-in destinations) chuyển thẳng dữ liệu vào: **Amazon S3, Amazon Redshift, Amazon OpenSearch Service, Splunk, và HTTP Endpoints**.
  - Tự động gom dữ liệu vào bộ đệm (Buffering theo dung lượng MB hoặc thời gian 60-900 giây) trước khi ghi.
  - Hỗ trợ nén dữ liệu (GZIP) và chuyển đổi định dạng sang Parquet/ORC tối ưu chi phí.

**Tài liệu tham khảo:** Amazon Kinesis Data Firehose, Streaming Data Delivery, Data Lake
</details>

---

### Câu hỏi 7
Một tổ chức muốn định tuyến tập trung các sự kiện phát sinh từ hơn 100 dịch vụ AWS khác nhau tới các đích xử lý phù hợp dựa trên nội dung chi tiết (payload content) của từng sự kiện. Dịch vụ nào cung cấp khả năng định tuyến sự kiện tập trung này?

A. Amazon SNS  
B. Amazon SQS  
C. Amazon EventBridge  
D. AWS Step Functions  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Amazon EventBridge** là bus sự kiện serverless (Serverless Event Bus) hiện đại:
  - Tự động nhận diện và thu thập sự kiện từ hầu hết các dịch vụ của AWS, ứng dụng SaaS đối tác (Salesforce, Datadog), hoặc custom application.
  - Cung cấp tính năng **Lọc sự kiện dựa trên nội dung (Content-based filtering / Event Patterns)**: Có thể so khớp chính xác giá trị trường, so sánh số học, tiền tố, hay địa chỉ IP CIDR trong payload JSON.
  - Hỗ trợ biến đổi dữ liệu (Input Transformers) trước khi chuyển tiếp tới hơn 20+ dịch vụ đích (Lambda, SQS, SNS, Step Functions...).
  - Tích hợp sẵn cơ chế lập lịch theo thời gian (Scheduled / Cron rules).

**Tài liệu tham khảo:** Amazon EventBridge, Event-Driven Architecture, Serverless Integration
</details>

---

### Câu hỏi 8
Một ứng dụng doanh nghiệp cũ (legacy application) đang sử dụng thư viện chuẩn Java Message Service (JMS) API trên hạ tầng on-premises. Đâu là giải pháp di chuyển (migration) lên AWS tốt nhất mà yêu cầu ít sự thay đổi về mã nguồn nhất?

A. Di chuyển sang Amazon SQS  
B. Di chuyển sang Amazon SNS  
C. Di chuyển sang Amazon MQ  
D. Viết lại ứng dụng bằng Kinesis  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Amazon MQ** là dịch vụ quản lý Message Broker tương thích hoàn toàn với các giao thức nhắn tin tiêu chuẩn công nghiệp: **JMS, AMQP, MQTT, OpenWire, STOMP**.
- Hỗ trợ hai engine mã nguồn mở phổ biến: **Apache ActiveMQ** và **RabbitMQ**.
- Doanh nghiệp chỉ cần trỏ lại connection string / endpoint của ứng dụng sang Amazon MQ broker mà **hầu như không cần phải viết lại code nghiệp vụ JMS hiện có**.
- SQS và SNS sử dụng API độc quyền của AWS, không tương thích giao thức JMS tiêu chuẩn nên sẽ đòi hỏi phải viết lại mã nguồn.

**Tài liệu tham khảo:** Amazon MQ, Message Brokers, JMS Migration
</details>

---

### Câu hỏi 9
Một ứng dụng đẩy các chỉ số tùy biến (Custom Metrics) lên Amazon CloudWatch. Đội ngũ muốn kích hoạt các hành động phản ứng tự động (như gửi email, chạy Lambda xử lý sự cố) khi các chỉ số này vượt quá một ngưỡng giới hạn định trước. Đâu là phương án tiếp cận TỐT NHẤT?

A. Viết script định kỳ gọi API CloudWatch để kiểm tra giá trị  
B. Sử dụng CloudWatch Alarms kết hợp với Amazon SNS  
C. Sử dụng EventBridge rule bắt các sự kiện CloudWatch events  
D. Dùng một hàm Lambda chạy liên tục kiểm tra  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **CloudWatch Alarms** được thiết kế chuyên biệt để theo dõi liên tục các giá trị Metric so với một ngưỡng xác định (Threshold).
- Khi trạng thái chuyển sang `ALARM`, CloudWatch Alarm sẽ tự động gửi thông báo tới một **Amazon SNS Topic**.
- Từ SNS Topic, thông điệp có thể kích hoạt gửi email thông báo cho quản trị viên, hoặc kích hoạt **AWS Lambda** để thực thi kịch bản tự động khắc phục, hoặc kích hoạt chính sách **Auto Scaling**.

**Tài liệu tham khảo:** CloudWatch Alarms, Automated Monitoring, Metric-Based Actions
</details>

---

### Câu hỏi 10
Một công ty muốn xây dựng cổng giao diện API Gateway để chuyển hướng các yêu cầu HTTP tới các hàm AWS Lambda khác nhau dựa trên đường dẫn URL (Path) của yêu cầu. Tính năng nào cho phép thực hiện việc này?

A. API Gateway Stages  
B. API Gateway Methods  
C. API Gateway Resources kết hợp với Lambda Integration  
D. API Gateway Authorizers  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Trong Amazon API Gateway, **Resources** đại diện cho các đường dẫn URL (ví dụ: `/users`, `/orders`, `/users/{id}`).
- Dưới mỗi Resource, ta định nghĩa các HTTP **Methods** (GET, POST, PUT, DELETE) và gắn liên kết (**Lambda Integration**) tới từng hàm Lambda tương ứng (ví dụ: `GET /users` gọi Lambda `ListUsers`, `POST /users` gọi Lambda `CreateUser`).
- Chế độ **Lambda Proxy Integration** là phương án khuyến nghị giúp chuyển giao toàn bộ request (headers, query params, body) vào hàm Lambda một cách tự nhiên và đơn giản nhất.

**Tài liệu tham khảo:** API Gateway, Lambda Integration, REST API Routing
</details>

---

### Câu hỏi 41
Một công ty SaaS cần tự động hóa quy trình chuyển dữ liệu khách hàng từ ứng dụng Salesforce về kho dữ liệu Amazon S3 để phục vụ phân tích nghiệp vụ. Giải pháp phải là dịch vụ được quản lý toàn diện (fully managed) và yêu cầu viết ít mã nguồn nhất. Dịch vụ AWS nào nên được sử dụng?

A. Amazon AppFlow  
B. AWS Glue  
C. Amazon Kinesis Data Firehose  
D. AWS DataSync  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **Amazon AppFlow** là dịch vụ tích hợp dữ liệu không cần code (No-Code Integration) được quản lý hoàn toàn giữa các ứng dụng **SaaS (Salesforce, SAP, Slack, ServiceNow, Zendesk)** và các dịch vụ lưu trữ AWS (**Amazon S3, Amazon Redshift**).
- Tích hợp sẵn các cơ chế bảo mật mã hóa qua KMS và hỗ trợ lập lịch hoặc truyền tải theo sự kiện.
- AWS Glue là dịch vụ ETL dành cho dữ liệu lớn nhưng không có các connector quản lý sẵn cho SaaS như AppFlow.
- DataSync dùng cho việc đồng bộ file server hoặc hệ thống lưu trữ NFS/SMB.

**Tài liệu tham khảo:** Amazon AppFlow, SaaS Integration
</details>

---

### Câu hỏi 42
Một đội ngũ phát triển đang xây dựng cổng truy vấn dữ liệu GraphQL API cho ứng dụng di động và muốn giảm thiểu tối đa việc phải quản lý hạ tầng máy chủ backend. Họ nên sử dụng dịch vụ AWS nào?

A. AWS AppSync  
B. Amazon API Gateway  
C. AWS Lambda  
D. Amazon Cognito  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS AppSync** là dịch vụ GraphQL API serverless được quản lý hoàn toàn của AWS:
  - Cho phép kết nối ứng dụng với nhiều nguồn dữ liệu (DynamoDB, Lambda, RDS, HTTP endpoints).
  - Tích hợp sẵn tính năng đồng bộ hóa dữ liệu thời gian thực (Real-time Subscriptions qua WebSocket).
  - Hỗ trợ lưu trữ đệm và lập trình ngoại tuyến (Offline access).
- Amazon API Gateway hỗ trợ mạnh về REST API, HTTP API và WebSocket API nhưng không chuyên biệt quản trị schema GraphQL như AppSync.

**Tài liệu tham khảo:** AWS AppSync, GraphQL APIs
</details>

---

### Câu hỏi 43
Một doanh nghiệp cần triển khai và vận hành các khối lượng công việc đóng gói container trực tiếp trên các máy chủ vật lý đặt tại trung tâm dữ liệu on-premises của họ, nhưng muốn quản lý thống nhất thông qua các dịch vụ của AWS. Họ nên sử dụng giải pháp nào?

A. Amazon ECS Anywhere  
B. Amazon EKS Anywhere  
C. AWS Outposts  
D. AWS Fargate  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **Amazon ECS Anywhere** cho phép mở rộng mặt phẳng điều khiển (Control Plane) của Amazon ECS xuống các máy chủ vật lý hoặc máy ảo on-premises của khách hàng.
- Khách hàng có thể quản trị vòng đời container on-premises đồng bộ với các container trên cloud thông qua AWS Console và API quen thuộc.
- EKS Anywhere dành riêng cho Kubernetes.
- AWS Outposts yêu cầu phải mua và lắp đặt tủ rack phần cứng chuyên dụng của AWS tại phòng máy.

**Tài liệu tham khảo:** Amazon ECS Anywhere, Hybrid Deployments
</details>

---

### Câu hỏi 44
Một đội ngũ phát triển ứng dụng di động muốn kiểm thử tự động ứng dụng của họ trên hàng loạt các thiết bị smartphone thật (real physical devices) chạy hệ điều hành Android và iOS trên nền tảng đám mây. Họ nên sử dụng dịch vụ nào?

A. AWS Device Farm  
B. AWS Amplify  
C. Amazon Pinpoint  
D. Amazon API Gateway  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Device Farm** là dịch vụ kiểm thử ứng dụng đám mây cung cấp quyền truy cập vào hàng trăm thiết bị di động thật (điện thoại, máy tính bảng) không bị can thiệp root.
- Cho phép chạy các kịch bản test tự động đồng thời trên nhiều mẫu máy, tạo video ghi hình, ảnh chụp màn hình và nhật ký lỗi chi tiết để phát hiện sự cố tương thích trước khi phát hành.

**Tài liệu tham khảo:** AWS Device Farm, Mobile Testing
</details>

---

### Câu hỏi 45
Một đội ngũ marketing muốn gửi các thông báo đẩy (push notifications), email và tin nhắn SMS được cá nhân hóa tới từng nhóm người dùng dựa trên phân tích hành vi thực tế của họ trong ứng dụng di động. Dịch vụ AWS nào nên được sử dụng?

A. Amazon Pinpoint  
B. Amazon SNS  
C. AWS Amplify  
D. Amazon SQS  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **Amazon Pinpoint** là dịch vụ tiếp thị đa kênh (Multi-channel Marketing) và phân tích tương tác người dùng:
  - Cho phép phân khúc người dùng (User Segmentation) dựa trên nhân khẩu học hoặc hành vi sử dụng ứng dụng.
  - Tự động hóa các chiến dịch gửi thông báo đẩy, email, SMS, và in-app messaging đúng đối tượng, đúng thời điểm.
- Amazon SNS chỉ là dịch vụ gửi thông báo kỹ thuật đơn thuần, không có công cụ phân khúc người dùng hay quản lý chiến dịch tiếp thị.

**Tài liệu tham khảo:** Amazon Pinpoint, User Engagement
</details>

---

### Câu hỏi 46
Một doanh nghiệp muốn tích hợp các khối lượng công việc Apache Kafka hiện có của họ với các dịch vụ phân tích và lưu trữ trên AWS. Dịch vụ AWS nào cung cấp một cụm môi trường Apache Kafka được quản lý toàn diện, có tính sẵn sàng cao mà không cần tự cài đặt và bảo trì cụm máy chủ?

A. Amazon MSK (Managed Streaming for Apache Kafka)  
B. Amazon Kinesis Data Streams  
C. Amazon SQS  
D. AWS Glue Streaming  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **Amazon MSK (Amazon Managed Streaming for Apache Kafka)** là dịch vụ được quản lý toàn diện giúp dễ dàng xây dựng và chạy các ứng dụng sử dụng Apache Kafka trên AWS:
  - Tương thích 100% với mã nguồn mở Apache Kafka (dễ dàng dùng lại các producer, consumer, Kafka Connect hiện có).
  - Tự động quản lý việc cấu hình máy chủ, cập nhật bản vá bảo mật và phân bổ cụm đa vùng Multi-AZ với tính sẵn sàng cao.
- Kinesis Data Streams là giải pháp streaming độc quyền của AWS, không tương thích với giao thức Kafka.

**Tài liệu tham khảo:** Amazon MSK, Streaming Data
</details>

---

## Tổng kết Chương Tích Hợp Ứng Dụng (Application Integration)

**Tổng số câu hỏi**: 16  
**Các chủ đề đã bao phủ**:
- Amazon SNS (Mô hình Pub/Sub, Cơ chế đẩy tin Push, Message Filtering)
- Amazon SQS (Hàng đợi Standard vs FIFO, Exactly-once, Message Groups)
- Mô hình SNS + SQS Fan-Out (Xòe quạt đa dịch vụ bất đồng bộ)
- Amazon Kinesis (Kinesis Data Streams với Shards, Kinesis Data Firehose nạp dữ liệu không cần code)
- AWS Step Functions (Máy trạng thái điều phối luồng công việc phức tạp, Xử lý lỗi Retry/Catch)
- Amazon EventBridge (Event Bus serverless, Lọc theo nội dung JSON, Hẹn giờ cron)
- Amazon MQ (Message Broker hỗ trợ giao thức JMS/AMQP cho ứng dụng legacy)
- CloudWatch Alarms (Kích hoạt tự động hóa dựa trên chỉ số Metric)
- Amazon API Gateway (Lambda Proxy Integration, Resources, Methods, Stages)
- Amazon AppFlow (Tích hợp dữ liệu SaaS Salesforce sang S3 không cần code)
- AWS AppSync (Dịch vụ GraphQL API đồng bộ thời gian thực)
- Amazon ECS Anywhere (Chạy container trên hạ tầng on-premises)
- AWS Device Farm (Kiểm thử ứng dụng trên thiết bị di động thật)
- Amazon Pinpoint (Tiếp thị đa kênh và phân khúc người dùng)
- Amazon MSK (Cụm Apache Kafka được quản lý hoàn toàn)
