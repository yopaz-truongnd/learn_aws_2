# Module 08: Tích Hợp Ứng Dụng (Application Integration)

## Tổng Quan
Các dịch vụ tích hợp ứng dụng giúp các thành phần phân tán liên lạc với nhau mà vẫn tách rời (loose coupling). Module này trình bày messaging, hàng đợi và các dịch vụ hướng sự kiện.

## Mục Tiêu Học Tập
- Triển khai hàng đợi message bằng SQS
- Xây hệ thống pub/sub bằng SNS
- Tạo kiến trúc hướng sự kiện bằng EventBridge
- Điều phối workflow bằng Step Functions
- Hiểu các mẫu tích hợp giữa dịch vụ

---

## 1. Amazon SQS (Simple Queue Service)

### SQS là gì?
- Dịch vụ **hàng đợi message** do AWS quản lý hoàn toàn
- Tách rời và mở rộng microservices
- **Throughput không giới hạn**, số message không giới hạn
- **Thời gian lưu**: 1 phút đến 14 ngày (mặc định 4 ngày)
- **Độ trễ thấp** (<10 ms)

### Loại queue của SQS

#### Standard Queue
- **Throughput không giới hạn**
- **At-least-once delivery** (một message có thể được giao nhiều lần)
- **Best-effort ordering** (message có thể đến sai thứ tự)
- Trường hợp dùng: cần throughput cao, thứ tự không quan trọng

#### FIFO Queue (vào trước ra trước)
- **Throughput giới hạn**: 300 message/giây (3.000 nếu gửi theo lô)
- **Exactly-once processing** (xử lý đúng một lần)
- **Giữ đúng thứ tự tuyệt đối**
- **Tên phải kết thúc bằng .fifo**
- Trường hợp dùng: thứ tự là bắt buộc (ví dụ giao dịch ngân hàng)

### Tính năng của SQS

**Kích thước message**
- **Tối đa 256 KB** mỗi message
- Dùng SQS Extended Client (Java) để lưu payload lớn trong S3

**Visibility Timeout**
- Khi một consumer nhận message, message bị ẩn với các consumer khác
- **Mặc định: 30 giây** (tối đa 12 giờ)
- Consumer phải xoá message, nếu không nó quay lại queue
- Gọi API `ChangeMessageVisibility` để gia hạn

**Long Polling**
- Chờ message tới (1-20 giây)
- Giảm số lời gọi API và chi phí
- **Cách bật**: đặt `ReceiveMessageWaitTimeSeconds` > 0

**Dead Letter Queue (DLQ)**
- Queue chứa các message xử lý thất bại
- Đặt ngưỡng **Maximum Receives**
- Dùng để gỡ lỗi message hỏng

**Delay Queue**
- Trì hoãn giao message tối đa **15 phút**
- Mặc định: 0 giây
- Ghi đè được cho từng message bằng `DelaySeconds`

**Thời gian lưu message**
- **1 phút đến 14 ngày**
- Mặc định: 4 ngày

### Bảo mật SQS
- **Mã hoá**:
  - Khi truyền: HTTPS
  - Khi lưu trữ: KMS
- **IAM policy**: kiểm soát quyền gọi API
- **SQS Access Policy**:
  - Truy cập chéo tài khoản
  - Cho dịch vụ khác ghi vào (S3, SNS)

### Mẫu dùng SQS

**Tách rời (decoupling)**
```
Producer → SQS Queue → Consumer (Auto Scaling theo độ dài queue)
```

**Fan-out cùng SNS**
```
SNS Topic → SQS Queue 1
         → SQS Queue 2
         → SQS Queue 3
```

---

## 2. Amazon SNS (Simple Notification Service)

### SNS là gì?
- Dịch vụ **messaging kiểu Pub/Sub**
- Gửi message tới **nhiều subscriber**
- **Topic**: điểm truy cập logic (publisher gửi vào đây)
- **Subscriber**: nhận mọi message

### Subscriber của SNS
- **SQS**: hàng đợi message
- **Lambda**: hàm serverless
- **HTTP/HTTPS**: webhook
- **Email**: thông báo qua email
- **SMS**: tin nhắn văn bản
- **Mobile Push**: app iOS, Android, Amazon
- **Kinesis Data Firehose**: đẩy vào S3, Redshift

### Tính năng của SNS

**Loại topic**
- **Standard**: best-effort ordering, at-least-once
- **FIFO**: đúng thứ tự, exactly-once
  - Throughput như SQS FIFO (300-3.000 message/giây)
  - Subscriber chỉ có thể là SQS FIFO queue

**Message Filtering**
- Lọc message theo attribute
- Subscriber chỉ nhận message liên quan
- Khai báo bộ lọc bằng JSON

Ví dụ filter policy:
```json
{
  "event": ["order_placed"],
  "price": [{"numeric": [">", 100]}]
}
```

**Kích thước message**
- **Tối đa 256 KB**

**Mẫu Fanout**
- Kết hợp SNS + SQS
- Một message SNS → nhiều SQS queue
- Tách rời hoàn toàn, không mất dữ liệu
- Mỗi queue có thể có consumer khác nhau

### Bảo mật SNS
- **Mã hoá**:
  - Khi truyền: HTTPS
  - Khi lưu trữ: KMS
- **IAM policy**: kiểm soát quyền gọi API
- **SNS Access Policy**:
  - Truy cập chéo tài khoản
  - Cho dịch vụ khác publish (S3, CloudWatch)

---

## 3. Amazon EventBridge (trước là CloudWatch Events)

### EventBridge là gì?
- **Event bus serverless**
- Phản ứng với sự kiện từ dịch vụ AWS, ứng dụng SaaS, ứng dụng của bạn
- Dùng **rule** để định tuyến sự kiện tới target
- **Kế nhiệm CloudWatch Events**

### Nguồn sự kiện
- **Dịch vụ AWS**: EC2, S3, RDS, CloudTrail...
- **Đối tác SaaS**: Datadog, Zendesk, Auth0...
- **Ứng dụng tự xây**

### Target
- **Lambda**: gọi function
- **Step Functions**: khởi chạy workflow
- **SNS/SQS**: gửi thông báo
- **Kinesis**: đẩy dữ liệu dạng luồng
- **ECS Task**: chạy container
- **CodePipeline**: khởi chạy pipeline
- **SSM**: chạy lệnh
- **Và hơn 20 loại khác...**

### Thành phần của EventBridge

**Event Bus**
- **Default Event Bus**: sự kiện của dịch vụ AWS
- **Partner Event Bus**: sự kiện của đối tác SaaS
- **Custom Event Bus**: sự kiện của ứng dụng bạn
- Đặt **permission** được để truy cập chéo tài khoản

**Rule**
- So khớp mẫu sự kiện (event pattern)
- Định tuyến tới một hoặc nhiều target
- Mỗi event bus có thể có nhiều rule

**Ví dụ event pattern**
```json
{
  "source": ["aws.ec2"],
  "detail-type": ["EC2 Instance State-change Notification"],
  "detail": {
    "state": ["terminated"]
  }
}
```

**Lịch (schedule)**
- **Cron expression**: `cron(0 12 * * ? *)`
- **Rate expression**: `rate(5 minutes)`

### EventBridge Schema Registry
- Khám phá, tạo, quản lý schema của sự kiện
- Sinh code binding cho ứng dụng
- Schema có phiên bản

### EventBridge và CloudWatch Events
- EventBridge = CloudWatch Events + thêm tính năng
- EventBridge hỗ trợ tích hợp SaaS
- EventBridge có Schema Registry
- Cùng API, cùng giá

---

## 4. AWS Step Functions

### Step Functions là gì?
- **Điều phối workflow kiểu serverless**
- Trình soạn workflow trực quan
- Điều phối Lambda, ECS, Fargate, Batch, SageMaker...
- Xử lý lỗi, thử lại, chạy song song

### Loại workflow

**Standard Workflow**
- **Thời gian chạy**: tối đa 1 năm
- **Tốc độ khởi chạy**: 2.000 mỗi giây
- **Giá**: theo số lần chuyển state
- **Trường hợp dùng**: workflow chạy lâu

**Express Workflow**
- **Thời gian chạy**: tối đa 5 phút
- **Tốc độ khởi chạy**: hơn 100.000 mỗi giây
- **Giá**: theo lượt chạy
- **Trường hợp dùng**: khối lượng lớn, chạy ngắn

### Các loại state

**Task**: làm việc (Lambda, ECS...)  
**Choice**: rẽ nhánh theo điều kiện  
**Parallel**: chạy các nhánh song song  
**Wait**: chờ một khoảng thời gian  
**Succeed**: kết thúc thành công  
**Fail**: kết thúc thất bại  
**Pass**: chuyển input sang output  
**Map**: lặp qua mảng  

### Ví dụ state machine
```json
{
  "StartAt": "ProcessOrder",
  "States": {
    "ProcessOrder": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:...",
      "Next": "CheckInventory"
    },
    "CheckInventory": {
      "Type": "Choice",
      "Choices": [{
        "Variable": "$.inStock",
        "BooleanEquals": true,
        "Next": "ShipOrder"
      }],
      "Default": "OrderFailed"
    },
    "ShipOrder": {
      "Type": "Task",
      "Resource": "arn:aws:lambda:...",
      "End": true
    },
    "OrderFailed": {
      "Type": "Fail"
    }
  }
}
```

### Xử lý lỗi
- **Retry**: tự thử lại có backoff
- **Catch**: bắt và xử lý lỗi
- **Timeout**: tránh chạy vô hạn

---

## 5. Amazon MQ

### Amazon MQ là gì?
- Dịch vụ **message broker** được quản lý
- Hỗ trợ **Apache ActiveMQ** và **RabbitMQ**
- Giao thức **MQTT, AMQP, STOMP, OpenWire**
- Dùng khi chuyển từ message broker on-premises lên

### Khi nào dùng
- **Amazon MQ**: chuyển ứng dụng cũ đang dùng giao thức mở
- **SQS/SNS**: ứng dụng cloud-native mới

### Tính năng của Amazon MQ
- Multi-AZ để sẵn sàng cao
- Tự động failover
- Mã hoá (khi lưu trữ bằng KMS, khi truyền bằng TLS)

---

## 6. Amazon Kinesis

### Họ dịch vụ Kinesis

#### Kinesis Data Streams
- **Truyền dữ liệu dạng luồng theo thời gian thực**
- Thu thập, xử lý, phân tích dữ liệu streaming
- **Thời gian lưu**: 1-365 ngày
- **Shard**: đơn vị throughput được cấp
  - Vào 1 MB/giây mỗi shard
  - Ra 2 MB/giây mỗi shard
- **Trường hợp dùng**: phân tích thời gian thực, xử lý log

#### Kinesis Data Firehose
- **Nạp dữ liệu streaming** vào đích
- **Gần thời gian thực** (tối thiểu 60 giây)
- **Đích**: S3, Redshift, ElasticSearch, Splunk, HTTP
- Tự động mở rộng, không có shard
- Biến đổi dữ liệu được bằng Lambda
- **Trường hợp dùng**: ETL, data lake

#### Kinesis Data Analytics
- **Phân tích thời gian thực** trên dữ liệu streaming
- Dùng **SQL hoặc Apache Flink**
- Phân tích dữ liệu từ Data Streams hoặc Firehose
- **Trường hợp dùng**: dashboard và metric thời gian thực

#### Kinesis Video Streams
- Truyền video từ thiết bị lên AWS
- Phân tích bằng ML, xử lý video
- **Trường hợp dùng**: nhà thông minh, camera an ninh

### Kinesis và SQS
- **Kinesis**: thời gian thực, nhiều consumer đọc cùng dữ liệu, giữ thứ tự theo shard
- **SQS**: message bị xoá sau khi tiêu thụ, đơn giản hơn

---

## 7. AWS AppSync

### AppSync là gì?
- Dịch vụ API **GraphQL** được quản lý
- Đồng bộ dữ liệu thời gian thực
- Hỗ trợ offline cho ứng dụng di động
- **Nguồn dữ liệu**: DynamoDB, Lambda, HTTP, RDS, ElasticSearch

### Tính năng của AppSync
- **GraphQL**: một endpoint cho truy vấn linh hoạt
- **Subscription**: cập nhật thời gian thực
- **Resolver**: chuyển truy vấn GraphQL thành lời gọi tới nguồn dữ liệu
- **Conflict resolution**: xử lý xung đột khi đồng bộ offline

---

## Tóm Tắt Các Mẫu Tích Hợp

### Đồng bộ
- **API Gateway + Lambda**: API kiểu RESTful
- **ALB + EC2/ECS**: cân bằng tải truyền thống

### Bất đồng bộ
- **SQS**: tách rời bằng hàng đợi
- **SNS**: fanout kiểu Pub/Sub
- **EventBridge**: định tuyến sự kiện

### Streaming
- **Kinesis**: luồng dữ liệu thời gian thực
- **Kafka (MSK)**: Apache Kafka được quản lý

### Workflow
- **Step Functions**: điều phối các dịch vụ
- **SWF**: dịch vụ workflow đời cũ

---

## Câu Hỏi Luyện Tập

**Q1.** Kích thước message tối đa trong SQS là bao nhiêu?
- A. 64 KB
- B. 128 KB
- C. 256 KB
- D. 1 MB

**Đáp án**: C

**Q2.** Dịch vụ nào xử lý message đúng một lần và giữ đúng thứ tự?
- A. SQS Standard
- B. SQS FIFO
- C. SNS Standard
- D. SNS FIFO

**Đáp án**: B

**Q3.** Làm sao gửi một message tới nhiều SQS queue?
- A. Dùng SQS fanout
- B. Dùng SNS topic với nhiều SQS subscriber
- C. Dùng Lambda để chuyển tiếp message
- D. Không làm được

**Đáp án**: B

**Q4.** Thời gian lưu tối đa của message SQS là bao lâu?
- A. 4 ngày
- B. 7 ngày
- C. 14 ngày
- D. 30 ngày

**Đáp án**: C

---

## Điểm Cần Nhớ

✅ SQS để tách rời, SNS để fanout kiểu pub/sub  
✅ SQS FIFO cho xử lý đúng một lần và đúng thứ tự  
✅ EventBridge cho kiến trúc hướng sự kiện (sự kiện AWS + SaaS)  
✅ Step Functions để điều phối workflow  
✅ Kinesis cho dữ liệu streaming thời gian thực  
✅ Dùng mẫu fanout SNS + SQS khi có nhiều consumer  
✅ Visibility timeout của SQS ngăn xử lý trùng  
✅ EventBridge tích hợp sẵn với hơn 20 dịch vụ AWS  
✅ Ứng dụng mới chọn SQS/SNS, chuyển đổi hệ thống cũ chọn Amazon MQ  
✅ Data Streams cho thời gian thực, Firehose cho gần thời gian thực  

---

**Module trước**: [Module 07: Security & Compliance](../07-Security/README.md)  
**Module tiếp theo**: [Module 09: Monitoring & Management](../09-Monitoring/README.md)
