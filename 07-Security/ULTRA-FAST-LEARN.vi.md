# 07: Bảo Mật và Tuân Thủ (Security & Compliance) - Tóm tắt Siêu Tốc 🚀

## Dịch vụ Quản lý Khóa AWS KMS (Key Management Service)

### Kiến thức Cốt lõi về KMS
- Dịch vụ **quản lý mã hóa dữ liệu** tập trung.
- Là tài nguyên cấp **Vùng (Regional)**.
- Đạt chứng nhận bảo mật phần cứng **FIPS 140-3 Level 3** (tiêu chuẩn mới).
- Toàn bộ hoạt động gọi khóa đều được kiểm toán chi tiết trong **AWS CloudTrail**.
- Chi phí: **$1/tháng** cho mỗi khóa do khách hàng tự quản lý (Customer Managed Key - CMK).

### Các loại Khóa Mã hóa
- **Khóa Đối xứng (Symmetric Key - AES-256)**: Dùng cùng 1 khóa duy nhất để mã hóa và giải mã. Không bao giờ lộ ra ngoài KMS. Phổ biến nhất.
- **Khóa Bất đối xứng (Asymmetric Key - RSA/ECC)**: Cặp khóa Công khai/Bí mật (Public/Private Key). Có thể tải Public Key về máy để mã hóa bên ngoài AWS.

### Phân loại Khóa trong KMS
- **AWS Managed Key**: Do AWS tự tạo và quản lý, hoàn toàn miễn phí, tự động xoay vòng (auto-rotate) hàng năm, có tiền tố `aws/service-name` (ví dụ: `aws/s3`, `aws/ebs`).
- **Customer Managed Key (CMK)**: Do người dùng tạo ($1/tháng), tùy chọn bật/tắt xoay vòng khóa, toàn quyền kiểm soát qua Key Policy.
- **AWS Owned Key**: Khóa nội bộ của AWS dùng chung cho các dịch vụ nền tảng, hoàn toàn miễn phí và người dùng không thể can thiệp hay nhìn thấy.

### Các Thao tác của KMS
- **Encrypt**: Mã hóa trực tiếp các gói dữ liệu nhỏ **< 4 KB**.
- **Decrypt**: Giải mã chuỗi ciphertext.
- **GenerateDataKey**: Tạo khóa mã hóa dữ liệu (Data Encryption Key - DEK) phục vụ cho cơ chế Envelope Encryption (dữ liệu > 4 KB).
- **Key Policies**: Bắt buộc phải có để kiểm soát quyền truy cập khóa KMS (nếu thiếu Key Policy, ngay cả tài khoản root cũng không truy cập được).

### Cơ chế Mã hóa Phong bì (Envelope Encryption)
1. Ứng dụng gọi KMS API `GenerateDataKey` $\rightarrow$ KMS trả về **Plaintext DEK** và **Encrypted DEK**.
2. Ứng dụng dùng Plaintext DEK để mã hóa khối lượng dữ liệu lớn (file, database, ổ đĩa).
3. Ứng dụng xóa ngay Plaintext DEK khỏi bộ nhớ RAM để đảm bảo an toàn.
4. Lưu trữ dữ liệu đã mã hóa kèm theo **Encrypted DEK** (Envelope). Khi cần giải mã, gửi Encrypted DEK lên KMS để giải mã lấy lại Plaintext DEK.

---

## AWS Secrets Manager
- Lưu trữ an toàn các **thông tin bí mật nhạy cảm** (mật khẩu database, API keys, credentials của bên thứ ba).
- Tích hợp tính năng **Tự động Xoay vòng Mật khẩu (Auto-rotation)** theo lịch trình thông qua AWS Lambda.
- Tích hợp sẵn với Amazon RDS/Aurora để tự động đổi mật khẩu DB mà không làm gián đoạn ứng dụng.
- Chi phí: **$0.40 / secret / tháng + $0.05 trên mỗi 10,000 API calls**.

### So sánh Secrets Manager vs SSM Parameter Store
| Tiêu chí | Secrets Manager | Systems Manager Parameter Store |
|---|---|---|
| **Tự động xoay vòng (Auto-rotation)** | ✅ Có sẵn (tích hợp Lambda) | ❌ Không có sẵn |
| **Tích hợp sâu với RDS** | ✅ Tự động đổi mật khẩu DB | ❌ Không |
| **Chi phí** | $0.40 / secret / tháng | **Miễn phí** (Standard Tier) |
| **Dung lượng tối đa** | 65 KB | 4 KB (Standard), 8 KB (Advanced) |
| **Mục đích chính** | Lưu mật khẩu, credential cần xoay định kỳ | Lưu cấu hình ứng dụng, chuỗi kết nối, cờ tính năng |

---

## AWS Systems Manager Parameter Store
- Lưu trữ cấu hình ứng dụng (Configuration) và mật khẩu đơn giản theo cấu trúc phân cấp cây thư mục (hierarchical: `/prod/db/url`).
- Hoàn toàn **Miễn phí** đối với Standard Tier.
- Tích hợp mượt mà với AWS CloudFormation, AWS Lambda, ECS, EC2.
- Hỗ trợ loại dữ liệu **SecureString** được mã hóa bảo vệ bằng AWS KMS.

---

## AWS CloudHSM
- Thiết bị phần cứng bảo mật chuyên dụng đạt chuẩn **FIPS 140-3 Level 3**.
- Phần cứng **dành riêng cho một khách hàng duy nhất (Single-tenant, Dedicated hardware)**, không chia sẻ với bất kỳ ai.
- Được triển khai trực tiếp vào bên trong VPC của khách hàng.
- **Khách hàng nắm toàn quyền kiểm soát và sở hữu khóa mã hóa** (AWS chỉ quản trị phần cứng, hoàn toàn không có quyền xem hay can thiệp vào khóa).
- Dành cho các tổ chức tài chính, chính phủ có quy định bắt buộc phải dùng thiết bị phần cứng mã hóa riêng biệt.

---

## AWS Certificate Manager (ACM)
- Khởi tạo, quản lý và triển khai các **chứng chỉ bảo mật SSL/TLS**.
- **Hoàn toàn Miễn phí** khi cấp phát chứng chỉ công khai cho các dịch vụ AWS (ALB, CloudFront, API Gateway).
- Hỗ trợ **Tự động Gia hạn chứng chỉ (Auto-renewal)**.
- **Lưu ý**: Chứng chỉ công khai do ACM cấp phát KHÔNG THỂ export ra ngoài để cài vào EC2 hay on-premises server (muốn dùng cho EC2 phải đứng sau ALB hoặc CloudFront).

---

## AWS WAF (Web Application Firewall)
- Tường lửa bảo vệ ứng dụng web ở **Tầng ứng dụng (Layer 7 - HTTP/HTTPS)**.
- Lọc traffic dựa trên: Địa chỉ IP, HTTP Headers, HTTP Body, chuỗi URI, chuỗi truy vấn (query string).
- Chống lại các lỗ hổng web phổ biến trong top OWASP: **SQL Injection, Cross-Site Scripting (XSS)**.
- **Rate-based Rules**: Giới hạn số lượng request từ một IP (ví dụ: chặn nếu > 2000 requests trong 5 phút) để chống brute-force và DDoS ứng dụng.
- Triển khai trên: **CloudFront, Application Load Balancer (ALB), Amazon API Gateway, AWS AppSync**.

---

## AWS Shield
- Dịch vụ chuyên dụng chống tấn công từ chối dịch vụ phân tán **DDoS Protection**.
- **Shield Standard**: Được kích hoạt tự động và **hoàn toàn Miễn phí** cho mọi khách hàng AWS, bảo vệ trước các cuộc tấn công tầng mạng/vận chuyển (Layer 3 và 4 như SYN Flood, UDP Reflection).
- **Shield Advanced**: Gói cao cấp trả phí ($3,000/tháng), hỗ trợ chống tấn công quy mô lớn tinh vi ở cả Layer 7, đội ngũ kỹ sư phản ứng nhanh DDoS (DDoS Response Team - SRT) hỗ trợ 24/7, và chính sách bảo vệ tài chính hoàn tiền khi chi phí tài nguyên AWS tăng vọt do bị tấn công (Cost Protection).

---

## Các Dịch vụ Giám sát & Phát hiện Nguy cơ An ninh

### Amazon GuardDuty
- Dịch vụ **phát hiện mối đe dọa (Threat Detection)** thông minh sử dụng Machine Learning.
- Phân tích liên tục các luồng dữ liệu độc lập: **AWS CloudTrail Management & S3 Data Events, VPC Flow Logs, DNS Query Logs, EKS Audit Logs**.
- Cảnh báo phát hiện: Các cuộc gọi API bất thường, instance bị nghi nhiễm mã độc/đào tiền ảo, hành vi dò quét cổng mạng (reconnaissance).
- Hoàn toàn không cần cài agent lên EC2, không gây ảnh hưởng tới hiệu năng hệ thống. Dùng thử miễn phí 30 ngày.

### Amazon Inspector
- Dịch vụ **đánh giá lỗ hổng bảo mật tự động (Automated Vulnerability Management)**.
- Quét và phát hiện các lỗ hổng phần mềm đã biết (CVE) và việc cấu hình sai lệch trên:
  - Máy ảo EC2 (thông qua AWS Systems Manager SSM Agent)
  - Container Images lưu trong Amazon ECR (quét lúc push và định kỳ)
  - Mã nguồn và thư viện phụ thuộc của AWS Lambda functions

### Amazon Macie
- Dịch vụ **bảo vệ an toàn dữ liệu nhạy cảm** bằng Machine Learning.
- Quét và tự động phát hiện thông tin nhận dạng cá nhân (**PII** - số thẻ tín dụng, số hộ chiếu, CCCD, thông tin ngân hàng) hoặc thông tin xác thực lưu trữ không an toàn trong **Amazon S3 Buckets**.
- Tích hợp với Amazon EventBridge để tự động hóa quy trình khóa hoặc cảnh báo vi phạm.

### AWS Config
- Dịch vụ **kiểm toán cấu hình và đánh giá mức độ tuân thủ (Compliance)** của toàn bộ tài nguyên AWS.
- Ghi lại toàn bộ lịch sử thay đổi cấu hình tài nguyên theo thời gian.
- Cung cấp các Config Rules (ví dụ: phát hiện S3 bucket có đang mở công khai hay không, EBS volume có được mã hóa hay không).
- Hỗ trợ cơ chế **Tự động Khắc phục (Auto-remediation)** thông qua Systems Manager Automation.

### AWS CloudTrail
- Dịch vụ **ghi nhật ký kiểm toán toàn bộ hoạt động gọi API (Audit Logging)** trong tài khoản AWS.
- Trả lời 4 câu hỏi: **AI (Who) - ĐÃ LÀM GÌ (What) - VÀO LÚC NÀO (When) - TỪ ĐÂU (Where/IP)**.
- Tra cứu lịch sử sự kiện trong 90 ngày (Event History) hoàn toàn miễn phí.
- Muốn lưu trữ dài hạn: Cấu hình gửi Trail về Amazon S3 hoặc CloudWatch Logs.
- **Management Events**: Miễn phí cho bản ghi đầu tiên (ghi nhận hoạt động đăng nhập, tạo/xóa tài nguyên).
- **Data Events**: Có tính phí (ghi nhận chi tiết các thao tác dữ liệu: S3 GetObject, PutObject, Lambda invoke).
- **CloudTrail Insights**: Tự động phát hiện các đợt bùng nổ gọi API bất thường bằng ML.

### So sánh CloudTrail vs CloudWatch vs AWS Config
| Dịch vụ | Câu hỏi trả lời / Mục đích chính |
|---|---|
| **AWS CloudTrail** | **AI** đã gọi API nào, lúc nào? (Nhật ký hành động người dùng/dịch vụ) |
| **Amazon CloudWatch** | Hệ thống đang chạy như thế nào? (Chỉ số hiệu năng Metrics, Logs ứng dụng, Alarms) |
| **AWS Config** | Tài nguyên đã bị thay đổi cấu hình ra sao so với chuẩn tuân thủ? (Lịch sử cấu hình) |

### Amazon Detective
- Hỗ trợ **điều tra chuyên sâu sự cố an ninh (Security Investigation)** bằng Machine Learning.
- Tự động xâu chuỗi, trực quan hóa và tìm nguyên nhân gốc rễ (Root Cause Analysis) từ dữ liệu của VPC Flow Logs, CloudTrail và GuardDuty.

### AWS Security Hub
- **Bảng điều khiển an ninh tập trung (Central Security Dashboard)**.
- Tổng hợp và đối chiếu toàn bộ các phát hiện (findings) từ GuardDuty, Inspector, Macie, IAM Access Analyzer, Firewall Manager.
- Kiểm tra tính tuân thủ theo các tiêu chuẩn công nghiệp: **CIS AWS Foundations Benchmark, PCI-DSS**.

### AWS Firewall Manager
- Quản lý tập trung các chính sách tường lửa xuyên suốt nhiều tài khoản trong **AWS Organizations**.
- Quản lý đồng bộ: AWS WAF, AWS Shield Advanced, Security Groups, VPC Network Firewall.
