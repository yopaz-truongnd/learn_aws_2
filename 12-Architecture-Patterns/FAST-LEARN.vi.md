# ⚡ Học Nhanh - Các Mẫu Thiết Kế Kiến Trúc (Architecture Patterns)

> **Thời gian hoàn thành**: 60-75 phút | **Tỷ trọng đề thi**: ~25-30%

## 🎯 Khái Niệm Bắt Buộc Phải Nắm Vững (5 Phút)

### Bảng Chọn Nhanh Mẫu Kiến Trúc (Pattern Selector)
```
ỨNG DỤNG WEB CỔ ĐIỂN?     → 3 Tầng (ALB + EC2 Auto Scaling + RDS Multi-AZ)
KHÔNG MÁY CHỦ, TẢI ĐỘT BIẾN? → Serverless (API Gateway + Lambda + DynamoDB)
TÁCH RỜI, GHÉP NỐI LỎNG?   → Hướng sự kiện / hàng đợi (SQS, SNS, EventBridge)
CÁC NHÓM PHÁT TRIỂN ĐỘC LẬP? → Microservices (ECS/EKS/Lambda + Cloud Map)
CHỐNG SẬP 1 DATA CENTER (AZ)?→ Multi-AZ (RDS Multi-AZ, ELB, Auto Scaling)
CHỐNG THẢM HỌA CẢ REGION?    → Multi-Region + Chiến lược DR (Route 53 failover)
ĐỌC NHIỀU, TRUY VẤN CHẬM?   → Bộ nhớ đệm Caching (CloudFront, ElastiCache, DAX)
AN NINH BẢO MẬT?             → Phòng thủ theo chiều sâu (WAF > SG/NACL > IAM > KMS)
```

**Mẹo ghi nhớ**: *"Web phân tầng, Microservices tách biệt, Serverless co giãn, Sự kiện ghép lỏng, Sao lưu chống thảm họa, Cache tăng tốc, Bảo mật đa tầng"*

### Các Quy Tắc Vàng Khi Làm Bài Thi Kiến Trúc
```
1. Tìm TỪ KHÓA CỐT LÕI trong yêu cầu đề bài:
   "least operational overhead" (ít gánh nặng vận hành nhất) → Chọn managed / serverless
   "highly available" (sẵn sàng cao)                       → Chọn Multi-AZ + Auto Scaling + ELB
   "decouple" / "buffer" (tách rời / đệm tải)              → Chọn SQS (hoặc SNS / EventBridge)
   "lowest cost" (chi phí thấp nhất)                       → Chọn Spot, Reserved, Savings Plans, Lifecycle
   "lowest latency globally" (độ trễ toàn cầu thấp nhất)   → Chọn CloudFront / Global Accelerator / Global DB
   "minimal downtime DR" (thời gian gián đoạn DR tối thiểu)→ Chọn Warm Standby / Multi-Site
2. Loại bỏ ngay các đáp án có điểm nghẽn đơn độc (Single Point of Failure - SPOF)
3. Loại bỏ các đáp án đòi hỏi can thiệp thủ công khi đã có dịch vụ tự động hóa của AWS
4. Ưu tiên chọn phương án Managed/Serverless cao nhất đáp ứng vừa đủ yêu cầu đề bài
```

---

## 📊 Bảng Tham Chiếu Nhanh

### 6 Trụ Cột của AWS Well-Architected Framework
| Trụ Cột (Pillar) | Ý Tưởng Cốt Lõi | Các Dịch Vụ Trọng Tâm |
| :--- | :--- | :--- |
| **Operational Excellence (Vận hành xuất sắc)** | Vận hành, giám sát, cải tiến liên tục | CloudFormation, CDK, CloudWatch, CI/CD |
| **Security (Bảo mật)** | Bảo vệ hệ thống và dữ liệu nhiều tầng | IAM, KMS, GuardDuty, CloudTrail, AWS Config |
| **Reliability (Độ tin cậy)** | Tự phục hồi sau sự cố, đáp ứng biến động | Multi-AZ, Auto Scaling, Route 53, AWS Backup |
| **Performance Efficiency (Hiệu quả hiệu năng)** | Chọn đúng loại tài nguyên cho tác vụ | Instance types tối ưu, CloudFront, Serverless |
| **Cost Optimization (Tối ưu chi phí)** | Tránh lãng phí, chỉ trả tiền khi dùng | Cost Explorer, Budgets, Savings Plans, Spot |
| **Sustainability (Tính bền vững)** | Giảm thiểu phát thải và tài nguyên thừa | Managed services, Auto Scaling, tắt node nhàn rỗi |

---

### Bảng Lựa Chọn Dịch Vụ: Compute / Database / Storage / Tích Hợp
| Nhu Cầu | Lựa Chọn Phù Hợp | Lý Do |
| :--- | :--- | :--- |
| Toàn quyền kiểm soát hệ điều hành (OS) | **EC2** | Cài đặt hệ điều hành riêng, phần mềm chuyên dụng, giấy phép đặc thù |
| Xử lý theo sự kiện, tác vụ ngắn (< 15 phút) | **Lambda** | Serverless, co giãn tức thì, thanh toán theo mili-giây |
| Container tự quản lý | **ECS / EKS** | Kiến trúc Microservices linh hoạt (EKS tương thích Kubernetes chuẩn) |
| Chạy Container không cần quản lý máy chủ | **Fargate** | Serverless containers, chỉ định CPU/RAM và khởi chạy |
| Cơ sở dữ liệu quan hệ + chuẩn ACID | **RDS / Aurora** | Hỗ trợ SQL chuẩn, giao dịch tài chính, quan hệ khóa ngoại |
| Cơ sở dữ liệu NoSQL, serverless, quy mô khủng | **DynamoDB** | Độ trễ dưới 10ms, tự co giãn dung lượng không giới hạn |
| Bộ nhớ đệm trong RAM (In-memory cache) | **ElastiCache** | Giảm tải đọc cho cơ sở dữ liệu quan hệ, phản hồi micro-giây |
| Kho phân tích dữ liệu lớn (Data Warehouse) | **Redshift** | Phân tích OLAP phức tạp trên hàng petabyte dữ liệu |
| Lưu trữ đối tượng, tệp tĩnh, Data Lake | **S3** | Độ bền 11 số 9, lưu trữ giá rẻ, máy chủ web tĩnh |
| Ổ đĩa khối hiệu năng cao gắn cho 1 EC2 | **EBS** | Ổ đĩa hệ điều hành và phân vùng dữ liệu tốc độ cao |
| Hệ thống tệp chia sẻ cho nhiều máy chủ Linux | **EFS** | Gắn đồng thời cho hàng nghìn EC2 qua giao thức NFS |
| Hệ thống tệp chia sẻ cho Windows / HPC | **FSx** | Hỗ trợ chuẩn SMB (Windows) hoặc Lustre (tính toán hiệu năng cao) |
| Giao tiếp đồng bộ (Synchronous) | **API Gateway / ALB** | Mô hình Request - Response theo thời gian thực |
| Giao tiếp bất đồng bộ (Asynchronous) | **SQS / SNS / EventBridge** | Ghép nối lỏng, đệm dữ liệu, phân tán sự kiện |
| Truyền phát luồng dữ liệu thời gian thực | **Kinesis / MSK** | Tiếp nhận và xử lý liên tục lượng lớn log, clickstream |

---

### So Sánh: SQS vs SNS vs EventBridge vs Kinesis
| Dịch Vụ | Mô Hình | Cơ Chế Người Tiêu Thụ | Trường Hợp Sử Dụng Điển Hình |
| :--- | :--- | :--- | :--- |
| **SQS** | Hàng đợi (Pull/Polling) | Một consumer nhận và xóa từng message | Đệm tải, tách rời tiến trình, phân phối cho dàn worker |
| **SNS** | Pub/Sub (Push) | Nhiều người đăng ký (Fan-out) cùng nhận | Bắn thông báo đồng thời cho nhiều hệ thống/email/SMS |
| **EventBridge** | Bus sự kiện kèm luật lọc | Nhiều đích đến (Targets) dựa trên luật | Điều phối sự kiện giữa AWS, ứng dụng SaaS và ứng dụng nội bộ |
| **Kinesis** | Luồng Streaming dữ liệu | Nhiều consumer cùng đọc lặp lại trên luồng | Xử lý dữ liệu lớn thời gian thực, đảm bảo thứ tự trong shard |

---

## 🔥 Các Chủ Đề Nóng Trong Kỳ Thi

### 1. Kiến Trúc 3 Tầng Cổ Điển (Classic 3-Tier)
```
Người dùng → Route 53 → CloudFront
              ↓
        ALB (PUBLIC Subnets)
              ↓
   EC2 Auto Scaling Group (PRIVATE Subnets, 2+ AZs)
              ↓
   RDS Multi-AZ + Read Replicas (PRIVATE Subnets)
   + ElastiCache giảm tải cho Database

CÁC TẦNG:
├── Tầng Trình Diễn (Presentation): Route 53, CloudFront, ALB
├── Tầng Ứng Dụng (Application):  EC2 Auto Scaling (Private)
└── Tầng Dữ Liệu (Data):          RDS / Aurora (Private)

THỰC HÀNH TỐT NHẤT:
├── Triển khai phân tán qua tối thiểu 2 Availability Zones (Multi-AZ)
├── Sử dụng Auto Scaling Group đảm bảo tính co giãn đàn hồi
├── Đặt bộ đệm ElastiCache phía trước database để giảm tải đọc
├── CHỈ CÓ Load Balancer (ALB) nằm trong Public Subnet
└── Các Security Group liên kết chéo (ALB SG → App SG → DB SG)
```

**Mẹo thi**: Web server và Database **BẮT BUỘC** đặt trong Private Subnet; chỉ Load Balancer tiếp xúc Internet công cộng. Read Replicas dùng để **MỞ RỘNG ĐỌC**, Multi-AZ dùng cho **TÍNH SẴN SÀNG CAO (HA)**.

---

### 2. Kiến Trúc Không Máy Chủ (Serverless)
```
Người dùng → CloudFront + S3 (Web tĩnh)
              ↓
        API Gateway (REST / HTTP / WebSocket)
              ↓
           AWS Lambda
          ↙          ↘
   Amazon DynamoDB    Amazon S3

DỊCH VỤ BỔ TRỢ:
├── Amazon Cognito: Đăng ký, đăng nhập và xác thực JWT
├── AWS Step Functions: Điều phối các quy trình nhiều bước (Workflows)
├── AWS X-Ray: Theo dõi vết (tracing) và phân tích điểm nghẽn
└── Amazon CloudWatch: Thu thập logs và metrics giám sát

LỢI ÍCH CỐT LÕI:
├── Không cần quản lý máy chủ hay hệ điều hành
├── Co giãn hoàn toàn tự động theo lưu lượng request
├── Chỉ thanh toán khi có code thực thi (không tốn chi phí chờ)
├── Sẵn sàng cao (HA) được tích hợp mặc định
└── Gánh nặng vận hành thấp nhất (Lowest operational overhead)
```

**Mẹo thi**: Cụm từ *"Unpredictable traffic"* (lưu lượng không thể đoán trước) + *"least operational overhead"* (ít công vận hành nhất) + *"pay per use"* = Chọn ngay giải pháp **Serverless (API Gateway + Lambda + DynamoDB)**.

---

### 3. Kiến Trúc Hướng Sự Kiện (Event-Driven)
```
PRODUCERS (S3, DynamoDB Streams, IoT Core, Custom App)
        ↓
EVENT ROUTING / QUEUE (EventBridge, SNS, SQS, Kinesis)
        ↓
CONSUMERS (AWS Lambda, ECS Tasks, EC2 Workers)

3 MẪU THIẾT KẾ CƠ BẢN:
├── Pub/Sub (SNS): 1 sự kiện → phát tán tới nhiều người nhận (Fan-out)
├── Queue (SQS): Producer nạp message → Consumer kéo về xử lý (Đệm tải)
└── Stream (Kinesis): Luồng dữ liệu liên tục có thứ tự theo Partition Key
```

**Mẫu Fan-out kinh điển (Thường xuất hiện trong bài thi)**:
```
Ứng dụng → SNS Topic → [SQS Hóa đơn, SQS Vận chuyển, Lambda Phân tích]
```

**Mẹo thi**: *"Gửi một sự kiện tới nhiều hệ thống xử lý độc lập"* = **SNS fan-out tới nhiều hàng đợi SQS**. *"Bảo vệ tầng backend khỏi bị sập do lượng truy cập đột biến"* = **Đặt SQS làm bộ đệm phía trước**.

---

### 4. Kiến Trúc Microservices
```
API Gateway / Application Load Balancer
   ↓              ↓              ↓
User Service   Order Service   Payment Service  ← Mỗi service có compute & DB riêng
  (Lambda)        (ECS)          (Lambda)
   ↓              ↓              ↓
DynamoDB       Aurora MySQL    DynamoDB
```
- **Khám phá dịch vụ (Service Discovery)**: Dùng **AWS Cloud Map** hoặc ECS Service Discovery để các container tự tìm thấy nhau qua tên miền nội bộ.
- **Giao tiếp liên dịch vụ**: Sử dụng SQS/SNS/EventBridge để đảm bảo tính bất đồng bộ và giảm phụ thuộc.
- **Điều phối quy trình**: Dùng **AWS Step Functions** thay vì gọi API lồng nhau phức tạp (tránh timeout).

---

### 5. So Sánh Đảm Bảo Tính Sẵn Sàng: Multi-AZ vs Multi-Region
- **Multi-AZ (Bảo vệ chống sập một Data Center trong một Region)**:
  - RDS Multi-AZ: Failover tự động sang máy chủ Standby trong 1-2 phút.
  - ELB: Cân bằng lưu lượng qua các EC2 instance ở nhiều AZ.
  - Auto Scaling Group: Tự động bổ sung máy chủ mới khi một AZ gặp sự cố.
- **Multi-Region (Bảo vệ chống thảm họa diện rộng toàn Region hoặc phục vụ người dùng toàn cầu)**:
  - Route 53: Định tuyến DNS dạng Failover, Latency-based hoặc Geolocation.
  - AWS Global Accelerator: Cung cấp 2 địa chỉ Anycast IP tĩnh kết nối thẳng vào mạng xương sống của AWS.
  - DynamoDB Global Tables: Cơ sở dữ liệu NoSQL đa vùng (Multi-Region Active-Active).
  - Aurora Global Database: Độ trễ đồng bộ xuyên Region dưới 1 giây.

---

### 6. Thang Đo Các Chiến Lược Khôi Phục Sau Thảm Họa (DR Strategies)

```
CHI PHÍ RẺ / PHỤC HỒI CHẬM  ───►  CHI PHÍ CAO / PHỤC HỒI TỨC THÌ

1. BACKUP & RESTORE  ──► RPO: vài giờ,       RTO: vài giờ đến vài ngày | $
2. PILOT LIGHT       ──► RPO: vài phút,      RTO: vài chục phút        | $$
3. WARM STANDBY      ──► RPO: vài giây,      RTO: vài phút             | $$$
4. MULTI-SITE ACTIVE ──► RPO: gần như 0,     RTO: gần như 0            | $$$$

TÀI NGUYÊN HOẠT ĐỘNG TẠI REGION DỰ PHÒNG:
├── Backup & Restore: Không có tài nguyên compute nào chạy; backup nằm ở S3/Glacier
├── Pilot Light:      Chỉ thành phần cốt lõi (Database nhân bản) hoạt động; Compute TẮT
├── Warm Standby:     Toàn bộ stack hoạt động nhưng ở QUY MÔ THU NHỎ (1 server nhỏ)
└── Multi-Site:       Chạy ĐẦY ĐỦ công suất ở cả 2 Region, cùng phục vụ lưu lượng
```

- **RPO (Recovery Point Objective)**: Lượng dữ liệu tối đa chấp nhận bị mất (tính bằng thời gian từ bản sao lưu gần nhất tới lúc gặp sự cố).
- **RTO (Recovery Time Objective)**: Thời gian tối đa chấp nhận để phục hồi hệ thống hoạt động trở lại.

---

### 7. Các Tầng Bộ Nhớ Đệm (Caching Layers)
1. **CloudFront**: Lưu cache nội dung tĩnh và động tại mạng lưới Edge Locations toàn cầu, giảm tải cho web server.
2. **API Gateway Caching**: Lưu cache phản hồi của API endpoint, giảm số lần gọi hàm Lambda hoặc backend.
3. **ElastiCache (Redis/Memcached)**: Lưu cache dữ liệu tính toán hoặc kết quả truy vấn cơ sở dữ liệu quan hệ (RDS/Aurora), độ trễ phản hồi < 1 mili-giây.
4. **DAX (DynamoDB Accelerator)**: Bộ đệm chuyên dụng gắn trực tiếp trước bảng DynamoDB, mang lại độ trễ phản hồi mức micro-giây.

---

### 8. An Ninh Phòng Thủ Theo Chiều Sâu (Defense in Depth)
- **Tầng Biên (Edge)**: AWS WAF (chặn IP xấu, SQL Injection, XSS), AWS Shield (chống tấn công DDoS).
- **Tầng Mạng (Network)**: VPC, Subnets riêng biệt, Security Groups (stateful), Network ACLs (stateless).
- **Tầng Ứng Dụng (Application)**: Xác thực IAM Roles, Cognito User Pools.
- **Tầng Dữ Liệu (Data)**: Mã hóa KMS (SSE-KMS) cho dữ liệu lưu trữ, chứng chỉ TLS/SSL (ACM) cho dữ liệu truyền tải.

---

## 💡 Các Kịch Bản Đề Thi Thường Gặp

### Kịch bản 1: Trang web tĩnh toàn cầu
**Câu hỏi**: Xây dựng website tĩnh độ trễ thấp cho người dùng toàn cầu với chi phí và công vận hành ít nhất.  
**✅ ĐÁP ÁN**: **Amazon S3 static website hosting + Amazon CloudFront CDN**.

### Kịch bản 2: API có lưu lượng biến thiên bất thường
**Câu hỏi**: Ứng dụng API có tải tăng giảm đột biến, yêu cầu chỉ trả phí khi có request, không quản lý OS/server.  
**✅ ĐÁP ÁN**: **Amazon API Gateway + AWS Lambda + Amazon DynamoDB**.

### Kịch bản 3: Giảm tải cho tầng xử lý đơn hàng
**Câu hỏi**: Tầng web bị nghẽn do tầng xử lý đơn hàng quá tải vào các đợt flash sale.  
**✅ ĐÁP ÁN**: **Chèn hàng đợi Amazon SQS vào giữa tầng Web và tầng Xử lý**; cấu hình Auto Scaling cho worker dựa trên chỉ số chiều sâu hàng đợi (Queue Depth / `ApproximateNumberOfMessagesVisible`).

### Kịch bản 4: Một sự kiện cần thông báo cho nhiều dịch vụ
**Câu hỏi**: Khi một đơn hàng hoàn tất, thông tin cần được gửi đồng thời và độc lập tới hệ thống Thanh toán, Vận chuyển và Phân tích dữ liệu.  
**✅ ĐÁP ÁN**: **Amazon SNS Topic phát tán (fan-out) tới các hàng đợi SQS riêng biệt** của từng hệ thống.

### Kịch bản 5: Chống chịu sự cố một Data Center bị sập
**Câu hỏi**: Ứng dụng web phải tiếp tục hoạt động trơn tru nếu một Availability Zone gặp sự cố hoàn toàn.  
**✅ ĐÁP ÁN**: **Application Load Balancer + Auto Scaling Group trên tối thiểu 2 AZs + RDS Multi-AZ**.

### Kịch bản 6: Khôi phục thảm họa chi phí thấp nhất
**Câu hỏi**: Ứng dụng nội bộ không quá quan trọng, chấp nhận thời gian ngừng hoạt động vài giờ, yêu cầu chi phí dự phòng rẻ nhất.  
**✅ ĐÁP ÁN**: **Chiến lược Backup and Restore** (sao lưu dữ liệu sang S3/Glacier, dựng lại bằng CloudFormation khi cần).

### Kịch bản 7: Khôi phục thảm họa với thời gian ngừng hoạt động gần bằng 0
**Câu hỏi**: Ứng dụng ngân hàng cốt lõi yêu cầu RTO và RPO tiệm cận bằng 0 khi cả Region gặp thảm họa.  
**✅ ĐÁP ÁN**: **Multi-Site Active-Active** kết hợp Route 53 và Aurora Global Database / DynamoDB Global Tables.

### Kịch bản 8: Tối ưu độ trễ đọc dữ liệu DynamoDB
**Câu hỏi**: Bảng DynamoDB chịu tải đọc cực lớn, cần độ trễ phản hồi xuống mức micro-giây.  
**✅ ĐÁP ÁN**: **DynamoDB Accelerator (DAX)**.

---

## 🚀 Ôn Tập Nhanh 5 Phút Cuối

### 6 Điều Cốt Lõi Phải Khắc Ghi
```
1. 6 TRỤ CỘT: Vận hành xuất sắc, Bảo mật, Độ tin cậy, Hiệu quả hiệu năng, Tối ưu chi phí, Tính bền vững.
2. 3 TẦNG CHUẨN: Public ALB → Private EC2 ASG → Private RDS Multi-AZ.
3. SERVERLESS: API Gateway + Lambda + DynamoDB (ít tốn công vận hành nhất).
4. TÁCH RỜI (DECOUPLE): SQS (hàng đợi đệm tải), SNS (phát tán fan-out), EventBridge (luật sự kiện).
5. THANG ĐO DR: Backup & Restore → Pilot Light → Warm Standby → Multi-Site.
6. CÁC LỚP CACHE: CloudFront (ở Edge) → ElastiCache (ở tầng App/DB) → DAX (chuyên trị DynamoDB).
```

### Các Sai Lầm Phổ Biến Cần Tuyệt Đối Tránh
❌ Nhầm lẫn giữa Multi-AZ (chống sập AZ) và Multi-Region (chống thảm họa toàn vùng hoặc phục vụ toàn cầu).  
❌ Chọn Read Replicas cho tính sẵn sàng cao (Read Replicas chỉ để chia sẻ tải đọc, muốn HA phải dùng Multi-AZ).  
❌ Chọn Multi-Site DR khi đề bài yêu cầu "giải pháp tối ưu chi phí" (Multi-Site là giải pháp đắt đỏ nhất).  
❌ Đặt EC2 backend hoặc cơ sở dữ liệu vào Public Subnet.  
❌ Ghép nối cứng các tầng ứng dụng thay vì dùng hàng đợi SQS để đệm tải.  
❌ Chọn ElastiCache khi đề bài yêu cầu tối ưu microsecond cho DynamoDB (phải chọn DAX).  
❌ Dùng Lambda cho tác vụ xử lý kéo dài quá 15 phút.  
❌ Bỏ qua từ khóa *"least operational overhead"* (hãy luôn ưu tiên dịch vụ Managed/Serverless).
