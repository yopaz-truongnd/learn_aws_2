# 14: Luyện Thi & Chiến Thuật Phòng Thi - Tóm Tắt Siêu Tốc 🚀

## Cấu Trúc Đề Thi AWS Certified Solutions Architect - Associate (SAA-C03)

### Thông Tin Kỳ Thi
- **Số lượng câu hỏi**: 65 câu (50 câu tính điểm + 15 câu thử nghiệm không tính điểm).
- **Thời gian làm bài**: 130 phút (2 giờ 10 phút) ~ trung bình 2 phút/câu.
- **Hình thức thi**: Trắc nghiệm 1 đáp án (Multiple choice) và chọn nhiều đáp án đúng (Multiple response).
- **Điểm đỗ**: 720 / 1000 điểm (tương đương 72%).
- **Lệ phí thi**: $150 USD.
- **Thời hạn chứng chỉ**: 3 năm.
- **Ngôn ngữ thi**: Tiếng Anh, Tiếng Nhật, Tiếng Hàn, Tiếng Trung giản thể.

### Các Miền Kiến Thức (Exam Domains)
| Miền Kiến Thức (Domain) | Tỷ Trọng Điểm |
| :--- | :--- |
| **Domain 1: Thiết Kế Kiến Trúc An Toàn & Bảo Mật (Secure Architectures)** | 30% |
| **Domain 2: Thiết Kế Kiến Trúc Có Khả Năng Phục Hồi (Resilient Architectures)** | 26% |
| **Domain 3: Thiết Kế Kiến Trúc Hiệu Năng Cao (High-Performing Architectures)** | 24% |
| **Domain 4: Thiết Kế Kiến Trúc Tối Ưu Hóa Chi Phí (Cost-Optimized Architectures)** | 20% |

---

## Các Chủ Đề Trọng Tâm Theo Từng Domain

### Domain 1: Kiến Trúc An Toàn & Bảo Mật (30%)
- ✅ **IAM**: Users, Groups, Roles, Policies (Identity & Resource-based), Permission Boundaries, MFA.
- ✅ **Mã Hóa Dữ Liệu**: AWS KMS (Customer Managed vs AWS Managed Keys, Envelope Encryption), CloudHSM, SSL/TLS (ACM).
- ✅ **Bảo Mật Mạng**: Security Groups (Stateful), Network ACLs (Stateless), AWS WAF, AWS Shield.
- ✅ **Bảo Vệ Dữ Liệu**: S3 Bucket Policies, Block Public Access, S3/EBS/RDS Encryption, S3 Versioning, MFA Delete.
- ✅ **Tuân Thủ & Kiểm Toán**: AWS CloudTrail (ghi log API call), AWS Config (quản lý trạng thái tuân thủ), GuardDuty, Inspector.

### Domain 2: Kiến Trúc Bền Vững & Chịu Lỗi (26%)
- ✅ **Tính Sẵn Sàng Cao (HA)**: Triển khai Multi-AZ, Auto Scaling Groups, Elastic Load Balancing (ALB/NLB).
- ✅ **Khôi Phục Sau Thảm Họa (DR)**: Backup & Restore, Pilot Light, Warm Standby, Multi-Site Active-Active; chỉ số RTO/RPO.
- ✅ **Tách Rời Hệ Thống (Decoupling)**: Amazon SQS (Standard vs FIFO, DLQ), Amazon SNS, EventBridge.
- ✅ **Độ Bền Dữ Liệu**: S3 (độ bền 11 số 9), RDS Multi-AZ, Aurora Global Database.

### Domain 3: Kiến Trúc Hiệu Năng Cao (24%)
- ✅ **Lưu Trữ**: Các lớp lưu trữ S3, các loại ổ đĩa EBS (gp3, io2), so sánh EFS vs FSx (Windows/Lustre).
- ✅ **Cơ Sở Dữ Liệu**: Phân biệt use-case RDS vs Aurora vs DynamoDB vs Redshift vs ElastiCache.
- ✅ **Bộ Nhớ Đệm**: CloudFront (ở Edge), ElastiCache (Redis/Memcached), DynamoDB Accelerator (DAX).
- ✅ **Điện Toán**: Các họ máy EC2, AWS Lambda (giới hạn 15 phút, 10 GB RAM), Containers (ECS/EKS/Fargate).
- ✅ **Mạng Kết Nối**: VPC Peering, Transit Gateway, Direct Connect, Site-to-Site VPN, Global Accelerator.

### Domain 4: Kiến Trúc Tối Ưu Chi Phí (20%)
- ✅ **Mô Hình Giá EC2**: On-Demand, Reserved Instances (Standard vs Convertible), Savings Plans, Spot Instances.
- ✅ **Tối Ưu Lưu Trữ**: S3 Lifecycle Rules, chuyển đổi gp2 sang gp3, S3 Intelligent-Tiering.
- ✅ **Công Cụ Quản Lý**: AWS Cost Explorer, AWS Budgets, Compute Optimizer, Trusted Advisor.
- ✅ **Right-Sizing**: Điều chỉnh cấu hình máy chủ và bộ nhớ Lambda sát với nhu cầu thực tế.
- ✅ **Serverless**: Tận dụng triệt để mô hình trả tiền theo sử dụng (Pay-per-use).

---

## 20 Dịch Vụ Cốt Lõi Cần Nằm Lòng
1. **IAM**: Phân quyền đặc quyền tối thiểu, AssumeRole, Cross-account access.
2. **EC2**: Các loại purchasing option, Placement Groups (Cluster, Spread, Partition).
3. **S3**: Storage classes, Object Lock, Lifecycle, Replication (CRR/SRR).
4. **VPC**: Subnetting, Route Tables, NAT Gateway vs NAT Instance, Gateway Endpoints vs Interface Endpoints (PrivateLink).
5. **ELB**: ALB (Layer 7 HTTP/HTTPS) vs NLB (Layer 4 TCP/UDP siêu nhanh) vs GWLB.
6. **Auto Scaling**: Dynamic scaling, Target tracking, Cooldown period, Lifecycle hooks.
7. **RDS**: Multi-AZ (tính sẵn sàng) vs Read Replicas (mở rộng đọc), Automated backups.
8. **Aurora**: Tự nhân bản 6 bản sao trên 3 AZ, Aurora Serverless, Global Database lag < 1s.
9. **DynamoDB**: Partition key, Sort key, GSI, LSI, On-Demand vs Provisioned, DAX, Streams.
10. **Lambda**: Giới hạn thực thi 15 phút, Cold starts, VPC integration, Concurrency.
11. **CloudFront**: Edge locations, Origin Access Control (OAC), Signed URLs vs Signed Cookies.
12. **Route 53**: Routing policies (Failover, Latency, Weighted, Geolocation), Health checks.
13. **SQS**: Standard (at-least-once, out-of-order) vs FIFO (exactly-once, strict order), Visibility Timeout, Dead-Letter Queue (DLQ).
14. **SNS**: Mô hình Pub/Sub, Fan-out pattern tới nhiều hàng đợi SQS, Topic filtering.
15. **CloudWatch**: Metrics, Alarms, Logs Insights, Synthetic canaries.
16. **CloudTrail**: Ghi log mọi lệnh gọi API trên tài khoản AWS, phát hiện kẻ xâm nhập.
17. **KMS**: Quản lý khóa mã hóa KMS CMK, Envelope encryption, Key policies.
18. **EBS**: gp3 (cơ sở 3.000 IOPS), io2 (cho DB siêu tải), Multi-Attach, EBS Snapshots.
19. **ElastiCache**: Redis (hỗ trợ cluster, sao lưu, Multi-AZ) vs Memcached (đơn giản, đa luồng).
20. **EventBridge**: Bus sự kiện trung tâm, lọc JSON payload theo nội dung, tích hợp SaaS.

---

## 10 Kịch Bản Đề Thi Kinh Điển

### Kịch bản 1: Sẵn sàng cao 99.99%
- **Đề bài**: Ứng dụng web cần đạt tính sẵn sàng cao tối đa, chống chịu sập trung tâm dữ liệu.
- **Đáp án**: **Multi-AZ + Auto Scaling Group + Application Load Balancer**.

### Kịch bản 2: Tối ưu chi phí cho tải cố định 24/7
- **Đề bài**: Giảm chi phí cho hệ thống máy chủ chạy ổn định liên tục trong 1-3 năm.
- **Đáp án**: **Reserved Instances hoặc Savings Plans** (kỳ hạn 3 năm, All Upfront).

### Kịch bản 3: Không quản lý hạ tầng máy chủ
- **Đề bài**: Ứng dụng mới yêu cầu loại bỏ hoàn toàn gánh nặng quản trị OS/hạ tầng.
- **Đáp án**: **Kiến trúc Serverless (S3 + CloudFront + API Gateway + Lambda + DynamoDB)**.

### Kịch bản 4: Yêu cầu RTO 1 giờ, RPO 15 phút
- **Đề bài**: Thiết lập chiến lược DR cho database với chi phí hợp lý.
- **Đáp án**: **Chiến lược Pilot Light** (sao chép dữ liệu liên tục, tắt máy chủ compute).

### Kịch bản 5: Chuyển dữ liệu khổng lồ 500 TB lên AWS
- **Đề bài**: Cần di chuyển 500 TB dữ liệu on-premises lên S3 trong vòng vài tuần với băng thông mạng hạn chế.
- **Đáp án**: **AWS Snowball Edge** (không truyền qua đường Internet).

### Kịch bản 6: Giảm tải đọc cho cơ sở dữ liệu quan hệ
- **Đề bài**: Cơ sở dữ liệu RDS bị quá tải đọc, ứng dụng cần phản hồi nhanh dưới 1 mili-giây.
- **Đáp án**: **Amazon ElastiCache** (Cache-aside pattern).

### Kịch bản 7: Truy vấn trực tiếp file log trên S3
- **Đề bài**: Phân tích dữ liệu tệp CSV/Parquet trên S3 bằng SQL mà không cần nạp vào DB.
- **Đáp án**: **Amazon Athena**.

### Kịch bản 8: Xử lý dữ liệu truyền phát thời gian thực
- **Đề bài**: Tiếp nhận hàng triệu sự kiện IoT/clickstream mỗi giây và phân tích tức thì.
- **Đáp án**: **Amazon Kinesis Data Streams kết hợp Lambda / Kinesis Analytics**.

### Kịch bản 9: Sao chép dữ liệu chống thảm họa xuyên vùng
- **Đề bài**: Đảm bảo dữ liệu tồn tại ở một Region khác cách xa hàng nghìn cây số.
- **Đáp án**: **S3 Cross-Region Replication (CRR)** hoặc **Aurora Global Database**.

### Kịch bản 10: Bảo mật toàn diện dữ liệu lưu trữ và truyền tải
- **Đề bài**: Dữ liệu bắt buộc phải được mã hóa ở mọi trạng thái.
- **Đáp án**: **AWS KMS (Mã hóa at-rest) + SSL/TLS qua ACM (Mã hóa in-transit)**.

---

## Các Bảng Tra Cứu Quyết Định Nhanh

### Bảng Chọn Lưu Trữ:
- **Lưu trữ đối tượng (Object)**: Amazon S3
- **Lưu trữ ổ đĩa khối (Block)**: EBS (gắn cho 1 EC2 trong 1 AZ)
- **Hệ thống tệp chia sẻ cho Linux (File)**: Amazon EFS (Multi-AZ, NFS)
- **Hệ thống tệp cho Windows**: Amazon FSx for Windows File Server (SMB)
- **Tính toán hiệu năng cao (HPC)**: Amazon FSx for Lustre
- **Lưu trữ lưu trữ lạnh giá rẻ (Archive)**: S3 Glacier Deep Archive

### Bảng Chọn Cơ Sở Dữ Liệu:
- **Quan hệ chuẩn SQL + ACID**: Amazon RDS hoặc Amazon Aurora
- **NoSQL Key-Value + Tài liệu JSON**: Amazon DynamoDB
- **Bộ nhớ đệm siêu tốc trong RAM**: Amazon ElastiCache (Redis/Memcached)
- **Kho phân tích dữ liệu lớn (OLAP)**: Amazon Redshift
- **Đồ thị mạng xã hội / Gian lận**: Amazon Neptune
- **Sổ cái bất biến (Ledger)**: Amazon QLDB
- **Dữ liệu chuỗi thời gian (IoT/Metrics)**: Amazon Timestream

---

## Từ Khóa "Vàng" Cần Để Ý Trong Câu Hỏi

| Từ Khóa Trong Đề Bài | Dịch Vụ / Giải Pháp Cần Tìm Kiếm |
| :--- | :--- |
| **"Lowest latency"** (Độ trễ thấp nhất) | CloudFront, ElastiCache, DynamoDB DAX |
| **"Real-time"** (Thời gian thực) | Kinesis Data Streams, Lambda |
| **"Most cost-effective"** (Hiệu quả chi phí nhất) | Spot Instances, S3 Glacier Deep Archive, Serverless |
| **"Least operational overhead"** (Ít công vận hành nhất) | Managed Services, Serverless (AWS Lambda, Fargate) |
| **"Decouple" / "Buffer"** (Tách rời / đệm tải) | Amazon SQS, SNS Fan-out, EventBridge |
| **"Disaster recovery with minimal downtime"** | Warm Standby, Multi-Site Active-Active |
| **"Fastest transfer of huge on-prem data"** | AWS Snowball Edge / Snowcone |
| **"Audit API activity"** (Kiểm toán ai gọi API nào) | AWS CloudTrail |
| **"Evaluate configuration compliance"** | AWS Config |

---

## Chiến Thuật Phòng Thi Đỉnh Cao

### Quản Lý Thời Gian
- Tổng thời gian: 130 phút cho 65 câu → Trung bình **2 phút cho mỗi câu**.
- Không bao giờ dừng lại ở một câu quá 3 phút: Nếu chưa chắc chắn, hãy chọn đáp án khả dĩ nhất, bấm **Flag for Review** (Đánh dấu xem lại) và chuyển sang câu tiếp theo.
- Hãy hoàn thành lượt đầu tiên trong khoảng 90-100 phút, dành 30 phút còn lại để rà soát các câu đã Flag.

### Phương Pháp Loại Trừ (Elimination Method)
- Luôn có ít nhất **2 đáp án sai rõ ràng** (ví dụ: đòi hỏi cấu hình thủ công phức tạp, kết hợp sai dịch vụ, đặt database ra public subnet, hoặc dùng dịch vụ đã lỗi thời).
- Loại bỏ ngay 2 đáp án sai đó để nâng cơ hội đúng lên 50%.
- So sánh 2 đáp án còn lại dựa trên **từ khóa tiêu chí của đề bài** (*"lowest cost"* hay *"highest performance"* hay *"least operational overhead"*).

### Lời Khuyên Tâm Lý:
- Đọc kỹ từng chữ trong câu hỏi, đặc biệt là câu kết thúc (*"Which solution meets these requirements with the LEAST..."*).
- Tin tưởng vào sự chuẩn bị kỹ lưỡng của bạn. Giữ tinh thần bình tĩnh, tự tin và tập trung! Chúc bạn đạt điểm số xuất sắc! 🍀💪
