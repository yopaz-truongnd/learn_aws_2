# Thẻ Ghi Nhớ Nhanh (Flashcards) - AWS SAA-C03

> Bộ thẻ ghi nhớ nhanh các khái niệm, dịch vụ và cặp so sánh cốt lõi thường gặp nhất trong kỳ thi

## 🎯 Hướng Dẫn Sử Dụng
- Ôn tập định kỳ theo phương pháp lặp lại ngắt quãng (Spaced Repetition).
- Tập trung vào các chủ đề dễ nhầm lẫn.
- Sử dụng để rà soát siêu tốc trong 24 giờ trước khi bước vào phòng thi.

---

## Auto Scaling & Cân Bằng Tải

**H: Mục đích của Cooldown Period trong Auto Scaling là gì?**  
Đ: Ngăn chặn việc co giãn quá nhanh và liên tục bằng cách tạm dừng các đợt mở rộng máy chủ tiếp theo cho tới khi thời gian cooldown kết thúc, giúp các chỉ số tải của các máy chủ mới ổn định trở lại.

**H: Bộ cân bằng tải nào hỗ trợ ánh xạ cổng động (Dynamic Port Mapping) cho Amazon ECS?**  
Đ: Application Load Balancer (ALB) và Network Load Balancer (NLB).

**H: Làm thế nào để bảo trì một máy chủ EC2 trong Auto Scaling Group mà không bị ASG tự động xóa hay thay thế?**  
Đ: Chuyển máy chủ sang trạng thái Standby, tiến hành bảo trì nâng cấp, sau đó chuyển máy chủ trở lại trạng thái InService.

---

## Dịch Vụ Lưu Trữ (Storage)

**H: Mô hình tính nhất quán dữ liệu của Amazon S3 là gì?**  
Đ: Nhất quán đọc-ngay-sau-khi-ghi mạnh mẽ (Strong Read-After-Write Consistency) cho mọi thao tác (PUT, DELETE, LIST).

**H: Làm thế nào để kích hoạt cơ chế WORM (Write Once Read Many) trên Amazon S3?**  
Đ: Bật tính năng S3 Object Lock ngay tại thời điểm khởi tạo Bucket (yêu cầu phải bật cả S3 Versioning).

**H: Sự khác biệt giữa S3 Pre-signed URL và CloudFront Signed Cookie?**  
Đ: Pre-signed URL cấp quyền truy cập cho từng tệp tin riêng lẻ; Signed Cookie cấp quyền truy cập tới nhiều tệp tin hoặc cả thư mục mà không cần sửa đường dẫn URL.

**H: Có thể gắn một ổ đĩa EBS xuyên qua nhiều Availability Zone khác nhau không?**  
Đ: Không. Muốn dùng dữ liệu ở AZ khác, bạn phải tạo bản chụp EBS Snapshot, sau đó khôi phục thành Volume mới tại AZ đích.

---

## Mạng & Truyền Dẫn (Networking)

**H: Hai loại VPC Endpoint khác nhau như thế nào?**  
Đ: Gateway Endpoints (chuyên dành cho S3 và DynamoDB - hoàn toàn MIỄN PHÍ) và Interface Endpoints (dựa trên AWS PrivateLink - có tính phí theo giờ và dung lượng dữ liệu).

**H: Sự khác biệt bản chất giữa Security Group và Network ACL?**  
Đ: Security Group là Stateful (tự động cho phép gói tin phản hồi quay lại), áp dụng ở cấp độ máy chủ/ENI và chỉ có luật Allow. Network ACL là Stateless (phải mở cả chiều Inbound và Outbound riêng), áp dụng ở cấp độ Subnet và hỗ trợ cả luật Allow lẫn Deny.

**H: Loại Placement Group nào tối ưu hóa độ trễ mạng thấp nhất cho tính toán hiệu năng cao (HPC)?**  
Đ: Cluster Placement Group (gộp các máy chủ vào sát nhau trong cùng 1 Availability Zone duy nhất).

---

## Cơ Sở Dữ Liệu (Databases)

**H: Sự khác biệt cốt lõi giữa RDS Multi-AZ và RDS Read Replicas?**  
Đ: Multi-AZ phục vụ Tính Sẵn Sàng Cao (High Availability) với cơ chế tự động Failover sang máy chủ Standby (máy Standby không dùng để đọc). Read Replicas phục vụ mở rộng năng lực đọc (Read Scaling) bất đồng bộ.

**H: Aurora Serverless mở rộng quy mô như thế nào?**  
Đ: Tự động điều chỉnh công suất tăng/giảm dựa trên các đơn vị ACU (Aurora Capacity Units) tùy theo lưu lượng truy vấn thực tế.

---

## Điện Toán & Container (Compute & Containers)

**H: Hàm AWS Lambda cần những quyền IAM nào để ghi log vào CloudWatch?**  
Đ: Bộ 3 quyền: `logs:CreateLogGroup`, `logs:CreateLogStream`, và `logs:PutLogEvents`.

**H: Chế độ mạng nào trong ECS cho phép áp dụng Security Group riêng cho từng Task?**  
Đ: Chế độ mạng `awsvpc` (mỗi task được cấp một ENI riêng).

---

## Phân Tích Dữ Liệu & Trí Tuệ Nhân Tạo (Analytics & AI/ML)

**H: Dịch vụ nào cho phép truy vấn trực tiếp dữ liệu trên S3 bằng SQL mà không cần thiết lập kho dữ liệu?**  
Đ: Amazon Athena (truy vấn SQL serverless).

**H: Dịch vụ AWS nào giúp trích xuất văn bản, bảng biểu và chữ viết tay từ tài liệu scan?**  
Đ: Amazon Textract (OCR thông minh).

**H: Dịch vụ nào chuyển đổi văn bản thành giọng nói tự nhiên?**  
Đ: Amazon Polly (Neural Text-to-Speech đa ngôn ngữ).

---

## Giám Sát & Bảo Mật (Monitoring & Security)

**H: Dịch vụ nào cung cấp khả năng theo dõi vết phân tán (Distributed Tracing) cho ứng dụng vi dịch vụ/serverless?**  
Đ: AWS X-Ray.

**H: Làm thế nào để tự động xoay vòng (rotate) mật khẩu cơ sở dữ liệu và API key định kỳ?**  
Đ: AWS Secrets Manager kết hợp với hàm AWS Lambda xoay vòng tự động.
