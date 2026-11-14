# 12: Mẫu Thiết Kế Kiến Trúc (Architecture Patterns) - Tóm Tắt Siêu Tốc 🚀

## Khung Kiến Trúc Tối Ưu AWS (Well-Architected Framework - 6 Trụ Cột)

### 1. Vận Hành Xuất Sắc (Operational Excellence)
- **Vận hành và giám sát** hệ thống liên tục.
- **Hạ tầng dưới dạng mã (IaC)**: Sử dụng AWS CloudFormation, AWS CDK.
- **Tự động hóa**: Xây dựng CI/CD pipelines.
- **Thay đổi nhỏ, thường xuyên**: Giảm thiểu rủi ro sự cố.
- **Học hỏi từ sự cố**: Thực hiện họp mổ xẻ đánh giá nguyên nhân gốc rễ (post-mortems).
- **Runbooks và Playbooks**: Tài liệu hóa các quy trình xử lý.

### 2. Bảo Mật (Security)
- **Định danh**: IAM, nguyên tắc đặc quyền tối thiểu (least privilege).
- **Phát hiện mối đe dọa**: AWS CloudTrail, GuardDuty, AWS Config.
- **Bảo vệ**: Mã hóa dữ liệu (khi lưu trữ - at-rest, khi truyền tải - in-transit).
- **Bảo vệ hạ tầng mạng**: VPC, Security Groups, NACLs.
- **Bảo vệ dữ liệu**: S3 Versioning, MFA Delete, sao lưu định kỳ.

### 3. Độ Tin Cậy & Khả Năng Phục Hồi (Reliability)
- **Khôi phục tự động sau sự cố**: Auto Scaling, Multi-AZ.
- **Thử nghiệm quy trình khôi phục**: Giả lập kịch bản lỗi (Chaos Engineering).
- **Tự động co giãn (Auto-scale)**: Linh hoạt theo tải thực tế.
- **Quản lý dung lượng**: Lựa chọn tài nguyên đúng kích cỡ (Right-sizing).
- **Nguyên tắc thiết kế**: Hệ thống phân tán, suy thoái mềm (graceful degradation).

### 4. Hiệu Quả Hiệu Năng (Performance Efficiency)
- **Chọn đúng loại tài nguyên**: Kiểu instance EC2, loại ổ đĩa lưu trữ.
- **Giám sát hiệu năng**: Amazon CloudWatch.
- **Thử nghiệm công nghệ mới**: Đánh giá kiến trúc định kỳ.
- **Mở rộng toàn cầu**: Triển khai Multi-region.
- **Ưu tiên Serverless**: AWS Lambda, AWS Fargate (không tốn công quản trị máy chủ).

### 5. Tối Ưu Hóa Chi Phí (Cost Optimization)
- **Chỉ trả cho những gì sử dụng**: Tắt các tài nguyên không dùng đến.
- **Reserved Instances / Savings Plans**: Cam kết dài hạn để nhận chiết khấu lớn (lên tới 72%).
- **Tối ưu quy mô (Right-sizing)**: Điều chỉnh thông số máy chủ sát nhu cầu thực tế.
- **Giám sát chi phí**: AWS Cost Explorer, AWS Budgets, Anomaly Detection.
- **Đo lường hiệu quả**: Đánh giá chi phí trên từng giao dịch nghiệp vụ.

### 6. Tính Bền Vững (Sustainability)
- **Giảm thiểu tác động môi trường**.
- **Sử dụng managed services**: Tối ưu hóa tỷ lệ khai thác phần cứng dùng chung của AWS.
- **Cắt giảm tài nguyên nhàn rỗi**: Dùng Auto Scaling linh hoạt.
- **Lựa chọn Region tối ưu**: Ưu tiên các Region có nguồn năng lượng tái tạo và phát thải carbon thấp.

---

## Kiến Trúc Đa Tầng (Multi-Tier Architecture)

### Ứng Dụng Web 3 Tầng Điển Hình
```
Người dùng → CloudFront → Route 53
  ↓
ALB (Public Subnet)
  ↓
EC2 Auto Scaling Group (Private Subnet)
  ↓
RDS Multi-AZ (Private Subnet)
```

**Thành phần cấu thành**:
- **Tầng Trình Diễn (Presentation)**: CloudFront, Route 53, ALB.
- **Tầng Ứng Dụng (Application)**: EC2 Auto Scaling (đặt trong private subnets).
- **Tầng Dữ Liệu (Data)**: RDS Multi-AZ (đặt trong private subnets).

**Đặc điểm nổi bật**:
- ✅ Tính sẵn sàng cao (Multi-AZ)
- ✅ Khả năng mở rộng linh hoạt (Auto Scaling)
- ✅ An ninh nhiều lớp (Private subnets, Security Groups phân lớp)
- ✅ Tối ưu hiệu năng phân phối (CloudFront CDN)

---

## Kiến Trúc Serverless

### Ứng Dụng Web Không Máy Chủ
```
Người dùng → CloudFront + S3 (tệp tĩnh)
  ↓
API Gateway
  ↓
AWS Lambda
  ↓
Amazon DynamoDB
```

**Lợi ích**:
- ✅ Hoàn toàn không cần quản lý máy chủ
- ✅ Tự động co giãn theo từng request
- ✅ Chỉ thanh toán cho thời gian thực thi thực tế
- ✅ Tích hợp sẵn tính sẵn sàng cao (High Availability)

**Trường hợp sử dụng**: Web apps, mobile backends, RESTful APIs, vi dịch vụ.

---

## Kiến Trúc Hướng Sự Kiện (Event-Driven Architecture)

### Mẫu 1: S3 → Lambda
```
S3 (tải tệp lên) → Lambda (xử lý tệp) → DynamoDB / S3
```
**Ứng dụng**: Xử lý ảnh/video, nạp dữ liệu ETL tự động.

### Mẫu 2: SNS Fan-out
```
Ứng dụng → SNS Topic → [SQS Queue 1, SQS Queue 2, Lambda Function]
```
**Ứng dụng**: Xử lý song song, một sự kiện gửi tới nhiều bên tiêu thụ khác nhau.

### Mẫu 3: EventBridge
```
Sự kiện AWS / SaaS → Amazon EventBridge → [Lambda, Step Functions, SQS]
```
**Ứng dụng**: Tự động hóa điều phối sự kiện giữa các dịch vụ đám mây và bên thứ ba.

---

## Các Mẫu Đảm Bảo Tính Sẵn Sàng Cao (HA Patterns)

### Triển Khai Đa Vùng Khả Dụng (Multi-AZ)
- **RDS Multi-AZ**: Tự động failover sang máy chủ Standby trong vòng 60-120 giây.
- **ELB (Elastic Load Balancing)**: Phân phối tải đồng đều qua nhiều AZ.
- **Auto Scaling Group**: Tự động cân đối số lượng instance đều giữa các AZ.
- **Amazon S3**: Tự động nhân bản dữ liệu qua tối thiểu 3 AZ với độ bền 11 số 9 (99.999999999%).

### Triển Khai Đa Khu Vực (Multi-Region)
- **Route 53**: Chính sách định tuyến Failover, Latency hoặc Geolocation.
- **AWS Global Accelerator**: Định tuyến lưu lượng qua mạng trục toàn cầu của AWS bằng IP Anycast tĩnh.
- **DynamoDB Global Tables**: Nhân bản dữ liệu đa chiều hai chiều giữa nhiều Region.
- **Aurora Global Database**: Độ trễ nhân bản cross-region dưới 1 giây.
- **CloudFront**: Hệ thống PoP / Edge locations phân tán trên toàn thế giới.

---

## Các Chiến Lược Khôi Phục Sau Thảm Họa (Disaster Recovery - DR)

| Chiến Lược DR | Chi Phí | Thời Gian Khôi Phục (RTO) | Mất Mát Dữ Liệu (RPO) | Đặc Điểm |
| :--- | :--- | :--- | :--- | :--- |
| **1. Backup & Restore** | Thấp nhất 🟢 | Chậm nhất (Hàng giờ đến hàng ngày) | Cao nhất (Theo chu kỳ backup) | Sao lưu định kỳ sang S3/Glacier, chỉ dựng hạ tầng khi xảy ra thảm họa |
| **2. Pilot Light** | Thấp - Trung bình | Vài chục phút | Thấp | Cốt lõi (Database) luôn chạy và đồng bộ dữ liệu; compute chỉ dựng khi cần |
| **3. Warm Standby** | Trung bình | Vài phút | Rất thấp | Bản sao thu nhỏ của hệ thống luôn chạy sẵn; mở rộng dung lượng khi failover |
| **4. Multi-Site Active-Active** | Cao nhất 🔴 | Thời gian thực (Gần như bằng 0) | Gần như bằng 0 | Toàn bộ hạ tầng chạy đầy đủ công suất song song ở từ 2 Region trở lên |

---

## Các Mẫu Tách Rời Hệ Thống (Decoupling Patterns)

### Mẫu Hàng Đợi SQS
```
Producer → Hàng đợi SQS → Consumer (Auto Scaling Group)
```
**Lợi ích**: Xử lý bất đồng bộ, đệm tải tránh sập hệ thống, producer và consumer mở rộng độc lập.

### Mẫu Cân Bằng Tải ALB
```
Người dùng → ALB → Target Groups (EC2, ECS, Lambda, IP)
```
**Lợi ích**: Phân phối tải thông minh tầng 7, kiểm tra sức khỏe (health checks) tự động loại bỏ node lỗi.

---

## Các Tầng Bộ Nhớ Đệm (Caching Layers)

### Tầng 1: CloudFront (Edge Caching)
- Lưu cache nội dung tĩnh và động tại các Edge location gần người dùng nhất.
- **TTL mặc định**: 24 giờ.
- **Mục tiêu**: Giảm độ trễ cho người dùng toàn cầu, giảm tải cho server gốc.

### Tầng 2: ElastiCache (Application Caching)
- Bộ nhớ đệm trong RAM (Redis / Memcached) cho ứng dụng và kết quả truy vấn cơ sở dữ liệu.
- Độ trễ phản hồi **dưới một phần nghìn giây (sub-millisecond)**.
- **Mục tiêu**: Tăng tốc các tác vụ đọc dữ liệu lặp đi lặp lại từ cơ sở dữ liệu quan hệ.

### Tầng 3: DynamoDB Accelerator (DAX)
- Bộ nhớ đệm chuyên dụng trong RAM gắn trực tiếp phía trước Amazon DynamoDB.
- Độ trễ phản hồi **ở mức micro-giây (microsecond)**.
- **Mục tiêu**: Tối ưu tối đa cho các workload đọc dày đặc (read-heavy) trên DynamoDB.

---

## Mẫu Kiến Trúc Microservices

### Dựa Trên Container (Docker)
```
ALB → ECS Fargate (Cloud Map Service Discovery)
  ↓
DynamoDB / RDS
```

### Dựa Trên Serverless
```
API Gateway → AWS Lambda Functions → DynamoDB
```

**Lợi ích**: Từng dịch vụ có thể triển khai, cập nhật mã nguồn và co giãn hoàn toàn độc lập.

---

## Mẫu An Ninh Phòng Thủ Theo Chiều Sâu (Defense in Depth)

```
CloudFront (AWS WAF + Shield) → ALB (Security Group) → Private Subnet (NACL) → EC2 (Security Group) → Dữ Liệu (KMS Encryption)
```

**Các lớp bảo vệ**:
1. **Lớp Biên (Edge)**: CloudFront, AWS WAF (chống SQLi, XSS), AWS Shield (chống DDoS).
2. **Lớp Mạng (Network)**: VPC, Subnet phân lập, NACLs (stateless), Security Groups (stateful).
3. **Lớp Ứng Dụng (Application)**: IAM Roles, nguyên tắc đặc quyền tối thiểu.
4. **Lớp Dữ Liệu (Data)**: Mã hóa KMS cho dữ liệu lưu trữ (at rest) và TLS cho dữ liệu di chuyển (in transit).

---

## Các Kịch Bản Thực Tế Điển Hình

### Kịch Bản 1: Trang Thương Mại Điện Tử Lớn
- **Giao diện**: S3 + CloudFront (Web tĩnh)
- **API**: API Gateway + AWS Lambda
- **Cơ sở dữ liệu**: DynamoDB (danh mục sản phẩm, giỏ hàng), Aurora Multi-AZ (đơn hàng, thanh toán)
- **Tìm kiếm**: Amazon OpenSearch Service
- **Bộ nhớ đệm**: Amazon ElastiCache

### Kịch Bản 2: Nền Tảng Xem Video Trực Tuyến
- **Lưu trữ**: Amazon S3 (Video gốc và phiên bản mã hóa)
- **Phân phối CDN**: Amazon CloudFront
- **Xử lý mã hóa video**: AWS Elemental MediaConvert
- **Xác thực người dùng**: Amazon Cognito
- **Bảo mật truy cập**: CloudFront Signed URLs / Signed Cookies

### Kịch Bản 3: Hệ Thống Phân Tích Dữ Liệu Lớn (Big Data Pipeline)
- **Thu thập**: Amazon Kinesis Data Streams
- **Xử lý luồng**: Kinesis Data Analytics hoặc Lambda
- **Kho Data Lake**: Amazon S3
- **Truy vấn**: Amazon Athena
- **Báo cáo trực quan**: Amazon QuickSight

---

## Mẹo Nhớ Nhanh Cho Bài Thi SAA-C03
- **Web 3 tầng**: Phân tách Presentation, Application, Data; đặt app và db trong private subnet.
- **Serverless**: Combo kinh điển: Lambda + API Gateway + DynamoDB + S3.
- **Tính sẵn sàng cao (HA)**: Multi-AZ + Auto Scaling + ELB.
- **Chiến lược DR**: Backup & Restore (rẻ nhất, RTO dài nhất) → Multi-Site (đắt nhất, RTO ~ 0).
- **Tách rời (Decoupling)**: Từ khóa SQS (bất đồng bộ, đệm tải), SNS (fan-out), EventBridge.
- **Phân tầng Cache**: CloudFront (ở Edge) → ElastiCache (ở tầng App/DB) → DAX (chỉ dành cho DynamoDB).
- **An ninh nhiều lớp**: Defense in Depth - không bao giờ dựa vào một lớp bảo vệ duy nhất.
- **Tối ưu chi phí**: Tắt máy nhàn rỗi, right-sizing, dùng Reserved / Savings Plans cho tải cố định.
