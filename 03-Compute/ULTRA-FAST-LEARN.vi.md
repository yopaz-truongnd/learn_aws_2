# 03: Compute Services - Tóm Tắt Siêu Tốc (Ultra Fast Learning) 🚀

## Các dòng máy ảo EC2 (Instance Types)
- **C (Compute)**: Tối ưu tính toán (CPU cao: mã hóa video, xử lý hàng loạt, máy chủ game).
- **R (RAM/Memory)**: Tối ưu bộ nhớ RAM (In-memory cache Redis/Memcached, Database lớn).
- **M (Medium/General)**: Đa dụng, cân bằng giữa CPU, RAM và Network (Web server, app server thông thường).
- **T (Burstable)**: Tiết kiệm chi phí, tích lũy CPU Credits để bùng nổ xung nhịp khi có traffic đột biến.
- **I (I/O)**: Tối ưu tốc độ đọc/ghi ổ cứng (NVMe SSD, phục vụ NoSQL, OLTP Database).
- **G / P**: GPU tăng tốc đồ họa, huấn luyện trí tuệ nhân tạo (Machine Learning/Deep Learning).

## Các mô hình giá mua EC2 (Pricing Models)
| Mô hình | Chiết khấu | Trường hợp sử dụng chuẩn trong đề thi |
|---|---|---|
| **On-Demand** | 0% (Giá gốc) | Workload ngắn hạn, khó dự đoán, giai đoạn dev/test thử nghiệm. |
| **Reserved Instances (RI)** | Lên tới 72% | Workload chạy liên tục ổn định 24/7 (cam kết 1 hoặc 3 năm). |
| **Savings Plans** | Lên tới 66–72% | Linh hoạt hơn RI (cam kết theo mức tiêu thụ $/giờ: EC2, Fargate, Lambda). |
| **Spot Instances** | Lên tới 90% | Xử lý hàng loạt, Render, Batch job có thể gián đoạn, chịu lỗi được. |
| **Dedicated Hosts** | Đắt nhất | Ràng buộc pháp lý nghiêm ngặt, hoặc mang license phần mềm riêng (BYOL). |

## 3 Loại lưu trữ gắn kèm EC2
- **Instance Store (Ephemeral)**: Ổ cứng gắn vật lý trực tiếp vào máy chủ mẹ. Tốc độ IOPS cực cao nhưng **mất toàn bộ dữ liệu khi Stop/Terminate**.
- **EBS (Elastic Block Store)**: Ổ cứng mạng (Network drive), bền bỉ, độc lập với vòng đời EC2. **Bị khóa chặt trong 1 Availability Zone (AZ)**.
- **EFS (Elastic File System)**: Hệ thống tệp mạng chia sẻ chung (NFS), tự động co giãn, dùng cho nhiều EC2 gắn đồng thời, **hỗ trợ Multi-AZ** (chỉ dành cho Linux).

## Nhóm vị trí máy ảo (Placement Groups)
- **Cluster**: Đặt tất cả EC2 trong **cùng 1 AZ**, mạng băng thông cao (10–100 Gbps), độ trễ siêu thấp ➜ Dành cho điện toán hiệu năng cao (HPC), Big Data.
- **Spread**: Đặt mỗi EC2 trên **các rack phần cứng vật lý hoàn toàn khác nhau** (tối đa 7 instances/AZ) ➜ Dành cho các ứng dụng tối quan trọng, tránh rủi ro sập cùng một tủ máy chủ.
- **Partition**: Chia các instance thành các phân vùng độc lập, các phân vùng không dùng chung rack ➜ Dành cho Hadoop, HDFS, Cassandra, Kafka.

## Tự động co giãn (Auto Scaling Group - ASG)
- **Target Tracking Scaling**: Giữ một chỉ số ở mức mục tiêu định trước (ví dụ: luôn duy trì CPU ở mức 50%).
- **Step Scaling**: Tăng/giảm số lượng instance theo các nấc cảnh báo CloudWatch Alarm.
- **Scheduled Scaling**: Co giãn theo lịch trình biết trước (ví dụ: tăng máy vào 9h sáng thứ Hai).
- **Cooldown Period**: Thời gian chờ (mặc định 300 giây) sau khi scale để hệ thống ổn định trước khi thực hiện lần scale tiếp theo.
- **Health Checks**: Mặc định là kiểm tra trạng thái máy ảo EC2. Khuyến nghị bật thêm **ELB Health Check** để thay thế máy ảo nếu web server bị lỗi ứng dụng.

## So sánh các bộ cân bằng tải (Elastic Load Balancing - ELB)
| Loại | Tầng mạng | Đặc điểm nổi bật | Kịch bản thi |
|---|---|---|---|
| **ALB (Application)** | Layer 7 (HTTP/HTTPS) | Định tuyến theo URL Path, Hostname, Headers, WebSockets | Web App hiện đại, Microservices, Containers |
| **NLB (Network)** | Layer 4 (TCP/UDP/TLS) | Hiệu năng siêu khủng (hàng triệu req/giây), độ trễ cực thấp, **cung cấp IP tĩnh** | Game server, tài chính ngân hàng, tải cực lớn |
| **GWLB (Gateway)** | Layer 3 (IP Packets) | Định tuyến lưu lượng qua các thiết bị tường lửa/IDS/IPS bên thứ 3 | An ninh mạng doanh nghiệp (GENEVE protocol) |

### Tính năng nâng cao của Load Balancer
- **Cross-Zone Load Balancing**: Phân phối đều lưu lượng sang tất cả instance ở mọi AZ (ALB luôn bật mặc định, NLB tắt mặc định).
- **Sticky Sessions (Session Affinity)**: Buộc một người dùng luôn được điều hướng về đúng một instance trong suốt phiên làm việc.
- **Connection Draining (Deregistration Delay)**: Chờ các request đang xử lý dở hoàn tất (1–3600 giây) trước khi gỡ bỏ instance lỗi.

## AWS Lambda (Serverless Compute)
- **Thời gian chạy tối đa**: **15 phút** (900 giây) cho mỗi lần gọi.
- **Bộ nhớ RAM**: Từ 128 MB đến 10.240 MB (10 GB). Tăng RAM sẽ tự động tăng năng lực CPU tương ứng.
- **Bộ nhớ tạm `/tmp`**: Mặc định 512 MB (mở rộng tối đa 10 GB).
- **Concurrency (Đồng thời)**: Mặc định 1.000 thực thi đồng thời mỗi Region (có thể yêu cầu tăng).
- **Tính tiền**: Số lượng request + Thời gian chạy tính theo đơn vị mili-giây (GB-seconds).

## Vận hành Container (ECS & EKS)
- **Amazon ECS**: Nền tảng quản lý Docker Container của AWS.
  - *EC2 Launch Type*: Tự quản lý và trả tiền cho cụm máy ảo EC2 chạy container.
  - *Fargate Launch Type (Serverless)*: Không cần quản lý máy ảo, chỉ cần định nghĩa CPU/RAM cho container.
- **Amazon EKS**: Dịch vụ Kubernetes được quản lý chuẩn quốc tế.
- **Phân biệt Role trong ECS**:
  - **Task Role**: Cấp quyền cho *mã nguồn ứng dụng bên trong container* (ví dụ quyền ghi vào S3/DynamoDB).
  - **Task Execution Role**: Cấp quyền cho *ECS Agent* (kéo image từ ECR, ghi log vào CloudWatch).

## Mẹo làm bài thi nhanh (Quick Exam Tips)
- Muốn định tuyến vi dịch vụ theo đường dẫn `/api` và `/users` ➜ **ALB (Path-based routing)**.
- Muốn cấp IP tĩnh cố định (Elastic IP) cho Load Balancer ➜ **Bắt buộc chọn NLB**.
- Xử lý tác vụ tính toán ngắn dưới 15 phút, kích hoạt theo sự kiện ➜ **AWS Lambda**.
- Chạy tác vụ Docker container mà không muốn vá OS hay quản lý máy ảo ➜ **AWS Fargate**.
- Tiết kiệm chi phí tối đa cho Batch Job chịu được mất điện thoại/mất máy giữa chừng ➜ **Spot Instances** (AWS gửi thông báo trước 2 phút khi thu hồi).
- Khởi động instance và chạy lệnh cài đặt tự động (bootstrap script) ngay lần đầu ➜ **EC2 User Data**.
