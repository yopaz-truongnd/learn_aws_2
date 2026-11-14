# Dịch vụ Bảo Mật (Security) - Câu hỏi luyện tập (Practice Questions)

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi luyện tập nguyên bản** được biên soạn cho mục đích học tập dựa trên tài liệu chính thức của AWS. Đây **KHÔNG PHẢI là đề thi thật** trích xuất từ kỳ thi chứng chỉ AWS.

## Câu hỏi Chuẩn Đề thi (SAA-C03)

---

### Câu hỏi 1
Một công ty muốn mã hóa dữ liệu lưu trữ (data at rest) trong Amazon S3 với toàn quyền kiểm soát các khóa mã hóa, bao gồm chính sách xoay vòng khóa tùy biến và nhật ký kiểm toán sử dụng khóa. Nên sử dụng phương thức mã hóa nào?

A. SSE-S3 (Server-Side Encryption with S3-Managed Keys)  
B. SSE-KMS với AWS managed keys  
C. SSE-KMS với Customer Managed Keys (CMK)  
D. SSE-C (Customer-Provided Keys)  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **SSE-KMS với Customer Managed Keys (CMK)** mang lại quyền kiểm soát cao nhất:
  - Cho phép người dùng tự tạo, quản lý, kích hoạt/vô hiệu hóa và cấu hình xoay vòng khóa.
  - Tích hợp với **AWS CloudTrail** để lưu vết kiểm toán đầy đủ mọi thao tác gọi khóa (ai, dịch vụ nào, khi nào).
  - Phân quyền chi tiết thông qua KMS Key Policies và Grants.
- SSE-S3 dùng khóa do AWS tự quản lý và không có nhật ký CloudTrail cho việc sử dụng khóa.
- SSE-KMS với AWS managed keys (`aws/s3`) không cho phép chỉnh sửa Key Policy hay tùy biến lịch xoay vòng.
- SSE-C yêu cầu client tự gửi khóa kèm theo mỗi request, AWS không lưu trữ khóa và không có kiểm toán CloudTrail.

**Bảng so sánh các phương thức mã hóa S3**:

| Phương thức | Quản lý khóa | Xoay vòng khóa | Nhật ký kiểm toán | Chi phí |
|---|---|---|---|---|
| **SSE-S3** | AWS | AWS tự xử lý | Không | Miễn phí |
| **SSE-KMS (AWS Managed)** | AWS | Tự động hàng năm | Có (CloudTrail) | Phí gọi KMS API |
| **SSE-KMS (CMK)** | Khách hàng | Tùy chọn hàng năm / thủ công | Có (CloudTrail) | $1/tháng + Phí gọi KMS API |
| **SSE-C** | Khách hàng tự cấp | Khách hàng tự quản trị | Không | Miễn phí |

**Tài liệu tham khảo:** AWS KMS, S3 Encryption, Customer Managed Keys
</details>

---

### Câu hỏi 2
Một ứng dụng cần lưu trữ thông tin xác thực cơ sở dữ liệu (database credentials) một cách an toàn và yêu cầu thông tin này phải được tự động xoay vòng (auto-rotate) sau mỗi 30 ngày. Dịch vụ AWS nào là PHÙ HỢP NHẤT?

A. AWS Systems Manager Parameter Store  
B. AWS Secrets Manager  
C. AWS KMS  
D. Amazon S3 với mã hóa  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Secrets Manager** được thiết kế chuyên biệt để quản lý, truy xuất và tự động xoay vòng các thông tin bí mật (mật khẩu, API token, chuỗi kết nối).
- Tích hợp sẵn tính năng tự động xoay vòng khóa không gián đoạn cho Amazon RDS, Amazon Aurora, Amazon DocumentDB, Amazon Redshift thông qua hàm AWS Lambda dựng sẵn.
- **SSM Parameter Store** (kể cả loại SecureString) không có tính năng tự động xoay vòng mật khẩu tích hợp sẵn.
- AWS KMS chỉ quản lý khóa mã hóa chứ không dùng để lưu trữ cặp user/password.

**So sánh Secrets Manager vs Parameter Store**:

| Tiêu chí | Secrets Manager | Parameter Store (Standard) | Parameter Store (Advanced) |
|---|---|---|---|
| **Tự động xoay vòng** | **Có (Sẵn có)** | Không | Không |
| **Tích hợp sẵn RDS** | **Có** | Không | Không |
| **Chi phí** | $0.40 / secret / tháng | **Miễn phí** | $0.05 / parameter / tháng |
| **Kích thước tối đa** | 64 KB | 4 KB | 8 KB |
| **Mục đích chính** | Mật khẩu DB, API keys cần xoay vòng | Cấu hình ứng dụng, cờ tính năng | Cấu hình phức tạp hơn |

**Tài liệu tham khảo:** AWS Secrets Manager, Secrets Rotation, Credential Management
</details>

---

### Câu hỏi 3
Một doanh nghiệp phải đảm bảo rằng toàn bộ các cuộc gọi API xuyên suốt tất cả các tài khoản trong AWS Organization đều được ghi nhật ký và lưu trữ trong 7 năm để tuân thủ quy định pháp lý. Cần cấu hình giải pháp nào?

A. CloudWatch Logs với thời gian lưu trữ 7 năm  
B. AWS CloudTrail lưu vào S3 bucket kết hợp với S3 Lifecycle chuyển sang S3 Glacier  
C. AWS Config với lưu trữ dài hạn  
D. VPC Flow Logs  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS CloudTrail** là dịch vụ chính thống ghi nhận lại mọi cuộc gọi API trong tài khoản AWS.
- Cấu hình một **Organization Trail** tại tài khoản quản trị (Management Account) để tự động thu thập nhật ký API của tất cả các tài khoản thành viên trong tổ chức và gửi về một S3 Bucket tập trung.
- Bật tính năng **Log File Validation** để đảm bảo tính toàn vẹn (chống giả mạo, chỉnh sửa file log).
- Thiết lập **S3 Lifecycle Rule** để tối ưu hóa chi phí: Lưu trữ ở S3 Standard trong 90 ngày đầu, sau đó chuyển sang S3 Glacier / Glacier Deep Archive và xóa sau 7 năm (2,555 ngày).

**Tài liệu tham khảo:** AWS CloudTrail, Compliance Logging, Long-term Retention
</details>

---

### Câu hỏi 4
Một công ty muốn phát hiện và tự động phản ứng với các mối đe dọa an ninh tiềm ẩn trong môi trường AWS của họ. Dịch vụ nào cung cấp khả năng phát hiện mối đe dọa thông minh (Intelligent Threat Detection)?

A. AWS CloudTrail  
B. Amazon GuardDuty  
C. AWS Config  
D. AWS Security Hub  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon GuardDuty** là dịch vụ phát hiện mối đe dọa an ninh thông minh, hoạt động liên tục bằng Machine Learning và đối chiếu Threat Intelligence.
- Tự động phân tích các luồng nhật ký độc lập: **VPC Flow Logs, DNS Query Logs, CloudTrail Management & S3 Data Events, EKS Audit Logs**.
- Có thể phát hiện: Máy ảo bị chiếm quyền điều khiển để đào tiền ảo (Crypto-mining), hành vi dò quét cổng mạng, thông tin xác thực bị rò rỉ và gọi từ IP độc hại.
- Khi phát hiện mối đe dọa, GuardDuty gửi sự kiện tới **Amazon EventBridge** để kích hoạt **AWS Lambda** tự động xử lý (cách ly máy ảo, thu hồi quyền IAM).

**Tài liệu tham khảo:** Amazon GuardDuty, Threat Detection, Security Automation
</details>

---

### Câu hỏi 5
Một doanh nghiệp cần đảm bảo rằng tất cả các S3 bucket trong tài khoản đều phải được bật mã hóa và không được phép để công khai (public). Dịch vụ nào có thể liên tục giám sát và đánh giá mức độ tuân thủ (compliance) của các tài nguyên này?

A. AWS CloudTrail  
B. AWS Config  
C. Amazon GuardDuty  
D. AWS Trusted Advisor  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Config** là dịch vụ liên tục theo dõi, ghi nhận và đánh giá cấu hình của các tài nguyên AWS so với các quy chuẩn mong muốn (Desired Configurations).
- Cung cấp các rule có sẵn (Managed Rules) như:
  - `s3-bucket-server-side-encryption-enabled`
  - `s3-bucket-public-read-prohibited`
  - `s3-bucket-public-write-prohibited`
- Khi tài nguyên vi phạm (Non-compliant), AWS Config có thể kích hoạt tính năng **Tự động khắc phục (Remediation)** thông qua Systems Manager Automation Document (ví dụ: tự động bật Block Public Access hoặc bật mã hóa).

**Phân biệt ba dịch vụ**:
- **AWS Config**: Cấu hình tài nguyên đang như thế nào? Có tuân thủ quy chuẩn không?
- **AWS CloudTrail**: Ai đã làm gì, gọi API nào vào lúc nào?
- **Amazon GuardDuty**: Có dấu hiệu bị tấn công hay xâm nhập trái phép không?

**Tài liệu tham khảo:** AWS Config, Compliance Monitoring, Configuration Management
</details>

---

### Câu hỏi 6
Một tổ chức muốn quản lý tập trung toàn bộ các phát hiện an ninh (security findings) từ nhiều tài khoản AWS và từ nhiều dịch vụ bảo mật khác nhau trên một giao diện duy nhất. Nên sử dụng dịch vụ nào?

A. Amazon GuardDuty  
B. AWS Security Hub  
C. AWS Config  
D. Amazon Inspector  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Security Hub** đóng vai trò là bảng điều khiển an ninh trung tâm (Single Pane of Glass).
- Tự động tổng hợp, chuẩn hóa và đánh giá mức độ ưu tiên của các phát hiện an ninh từ:
  - Amazon GuardDuty (phát hiện xâm nhập)
  - Amazon Inspector (quét lỗ hổng)
  - Amazon Macie (phát hiện dữ liệu nhạy cảm)
  - AWS IAM Access Analyzer (phân tích quyền truy cập ngoài)
  - AWS Firewall Manager (chính sách tường lửa)
  - AWS Config (đánh giá cấu hình)
- Tự động kiểm tra mức độ tuân thủ theo các tiêu chuẩn công nghiệp: **CIS AWS Foundations Benchmark, PCI-DSS, AWS Foundational Security Best Practices**.

**Tài liệu tham khảo:** AWS Security Hub, Centralized Security Management
</details>

---

### Câu hỏi 7
Một công ty muốn rà soát và phát hiện xem các S3 bucket của họ có chứa dữ liệu định danh cá nhân nhạy cảm (Personally Identifiable Information - PII) như số thẻ tín dụng hay số hộ chiếu không. Nên sử dụng dịch vụ nào?

A. Amazon GuardDuty  
B. Amazon Macie  
C. AWS Config  
D. Amazon Inspector  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon Macie** là dịch vụ bảo mật dữ liệu sử dụng Machine Learning và so khớp mẫu nhận dạng (Pattern Matching) để tự động phát hiện, phân loại và bảo vệ dữ liệu nhạy cảm lưu trong Amazon S3.
- Phát hiện các loại dữ liệu nhạy cảm: Số thẻ tín dụng, số căn cước/hộ chiếu, số tài khoản ngân hàng, hồ sơ y tế, thông tin đăng nhập và khóa bí mật.
- Macie cũng kiểm tra các lỗ hổng cấu hình S3 như bucket đang mở công khai hoặc chưa được mã hóa.

**Tài liệu tham khảo:** Amazon Macie, Data Protection, PII Detection
</details>

---

### Câu hỏi 8
Một công ty muốn phân tích các chính sách IAM để phát hiện xem có tài nguyên nào (S3 bucket, IAM role, KMS key...) đang vô tình bị chia sẻ cho các đối tượng hoặc tài khoản bên ngoài AWS Organization hay không. Dịch vụ nào cung cấp tính năng này?

A. AWS IAM Policy Simulator  
B. IAM Access Analyzer  
C. AWS Trusted Advisor  
D. AWS Config  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **IAM Access Analyzer** sử dụng phương pháp chứng minh toán học (Automated Reasoning) để phân tích các Resource-based Policies (S3 bucket policies, KMS key policies, IAM role trust policies, SQS queue policies, Lambda permissions).
- Giúp cảnh báo chính xác tài nguyên nào có thể được truy cập từ bên ngoài khu vực tin cậy (Zone of Trust / AWS Organization).
- Ngoài ra, IAM Access Analyzer còn hỗ trợ kiểm tra cú pháp và sinh ra chính sách IAM theo nguyên tắc đặc quyền tối thiểu (Least Privilege) dựa trên lịch sử CloudTrail.

**Tài liệu tham khảo:** IAM Access Analyzer, Policy Analysis, External Access Detection
</details>

---

### Câu hỏi 9
Một ứng dụng web cần được bảo vệ trước các cuộc tấn công khai thác lỗ hổng web phổ biến như SQL Injection và Cross-Site Scripting (XSS). Dịch vụ AWS nào cung cấp khả năng bảo vệ này?

A. AWS Shield  
B. AWS WAF  
C. Security Groups  
D. Network ACLs  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS WAF (Web Application Firewall)** là tường lửa ứng dụng web hoạt động ở tầng 7 (Layer 7 - HTTP/HTTPS).
- Cho phép tạo các quy tắc lọc yêu cầu web dựa trên payload: phát hiện và chặn các mẫu tấn công **SQL Injection, XSS**, chặn IP theo quốc gia (Geo-match), giới hạn tần suất gửi request (Rate-based rules).
- Có thể triển khai trực tiếp trên: **CloudFront, Application Load Balancer (ALB), Amazon API Gateway, AWS AppSync**.
- Security Group và NACL hoạt động ở Layer 4, không kiểm tra được nội dung gói tin HTTP để ngăn chặn SQLi hay XSS.

**Tài liệu tham khảo:** AWS WAF, Web Application Security, OWASP Protection
</details>

---

### Câu hỏi 10
Một công ty muốn bảo vệ website khỏi các đợt tấn công từ chối dịch vụ phân tán (DDoS) quy mô lớn, đồng thời cần chính sách bảo vệ tài chính (Cost Protection) để không bị tính phí phát sinh khi tài nguyên tự động mở rộng do bị tấn công. Dịch vụ nào đáp ứng yêu cầu này?

A. AWS WAF  
B. AWS Shield Standard  
C. AWS Shield Advanced  
D. Security Groups  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **AWS Shield Advanced** là dịch vụ chống DDoS cao cấp:
  - Bảo vệ đa tầng (Layer 3, 4 và Layer 7).
  - Hỗ trợ 24/7 từ đội ngũ kỹ sư chuyên trách phản ứng nhanh DDoS (AWS DDoS Response Team - DRT).
  - Cung cấp tính năng **Bảo vệ Chi phí (Cost Protection)**: Bồi hoàn chi phí tài nguyên phát sinh (EC2, ELB, CloudFront, Route 53) do lưu lượng DDoS gây ra trong đợt tấn công.
- AWS Shield Standard chỉ là bản miễn phí cơ bản bảo vệ Layer 3/4, không có đội ngũ DRT và không có Cost Protection.

**Tài liệu tham khảo:** AWS Shield Advanced, DDoS Protection, Cost Protection
</details>

---

### Câu hỏi 11
Một công ty cần quét và phát hiện các lỗ hổng phần mềm đã biết (CVE) trên các máy ảo EC2 và các container images lưu trong Amazon ECR. Nên sử dụng dịch vụ nào?

A. Amazon GuardDuty  
B. Amazon Inspector  
C. AWS Security Hub  
D. Amazon Macie  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon Inspector** là dịch vụ tự động quản lý và rà quét lỗ hổng bảo mật:
  - Tự động phát hiện các lỗ hổng phần mềm (Common Vulnerabilities and Exposures - CVE) và độ phơi nhiễm mạng không mong muốn trên **Amazon EC2 instances**, **container images trong Amazon ECR**, và **mã nguồn AWS Lambda functions**.
  - Đối với EC2, Inspector sử dụng AWS Systems Manager SSM Agent để thu thập danh sách gói phần mềm cài đặt và đối chiếu với cơ sở dữ liệu lỗ hổng bảo mật.
  - Cung cấp điểm số rủi ro (Inspector Score) từ Low đến Critical kèm hướng dẫn khắc phục cụ thể.

**Tài liệu tham khảo:** Amazon Inspector, Vulnerability Assessment, CVE Detection
</details>

---

### Câu hỏi 12
Một công ty muốn bắt buộc toàn bộ các EC2 instance mới được tạo trong tất cả các tài khoản thành viên của AWS Organization phải có ổ đĩa EBS được mã hóa. Làm cách nào để thực thi quy tắc này một cách tập trung và ngăn chặn triệt để?

A. Dùng AWS Config rule kết hợp khắc phục thủ công  
B. Áp dụng Service Control Policy (SCP) trong AWS Organizations  
C. Cấu hình IAM policy trên từng người dùng  
D. Viết hàm AWS Lambda để kiểm tra instance  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Service Control Policies (SCPs)** trong AWS Organizations cung cấp cơ chế kiểm soát phòng ngừa tập trung (Preventive Controls) ở cấp độ toàn tổ chức.
- Khi áp dụng một SCP với điều kiện `"ec2:Encrypted": "false"` và hiệu lực `Deny` cho hành động `ec2:RunInstances` và `ec2:CreateVolume`, bất kỳ ai trong các tài khoản thành viên (kể cả tài khoản Admin hay Root của member account) cũng **không thể tạo ổ đĩa hoặc máy ảo nếu không bật mã hóa**.
- AWS Config là cơ chế phát hiện (Detective Control) - instance vi phạm vẫn được tạo ra trước khi Config phát hiện.
- IAM Policy trên từng user rất khó quản lý tập trung và Admin của tài khoản thành viên có thể tự sửa quyền.

**Tài liệu tham khảo:** AWS Organizations SCPs, Preventive Controls
</details>

---

### Câu hỏi 13
Một tổ chức tài chính yêu cầu các tài liệu lưu trữ trong Amazon S3 tuyệt đối không được phép chỉnh sửa hoặc xóa trong vòng 7 năm để tuân thủ quy định pháp luật, và ngay cả tài khoản AWS Root cũng không có quyền xóa hay ghi đè. Cần cấu hình tính năng nào?

A. S3 Versioning kết hợp S3 Lifecycle policies  
B. S3 Object Lock ở chế độ Compliance Mode  
C. S3 Object Lock ở chế độ Governance Mode  
D. S3 MFA Delete  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **S3 Object Lock** áp dụng mô hình WORM (Write Once, Read Many) để ngăn chặn việc xóa hoặc ghi đè object trong khoảng thời gian lưu giữ xác định.
- **Compliance Mode (Chế độ Tuân thủ)**:
  - Object bị khóa tuyệt đối và **KHÔNG MỘT AI, KỂ CẢ TÀI KHOẢN ROOT**, có thể xóa phiên bản object hoặc rút ngắn thời gian lưu giữ đã cấu hình.
  - Đạt tiêu chuẩn khắt khe của các cơ quan quản lý tài chính (SEC Rule 17a-4, FINRA, HIPAA).
- Governance Mode vẫn cho phép người dùng có quyền đặc biệt (`s3:BypassGovernanceRetention`) xóa hoặc thay đổi thời gian lưu giữ.

**Tài liệu tham khảo:** S3 Object Lock, WORM Compliance
</details>

---

### Câu hỏi 14
Một công ty muốn cấp quyền truy cập tạm thời với đặc quyền tối thiểu cho một đơn vị kiểm toán bên thứ ba (Third-party Vendor) vào thực hiện nhiệm vụ trong tài khoản AWS của họ. Đâu là phương án tiếp cận TỐT NHẤT và AN TOÀN NHẤT?

A. Tạo tài khoản IAM User với mật khẩu và gửi cho vendor  
B. Chia sẻ thông tin đăng nhập của tài khoản Root trong thời gian ngắn  
C. Tạo một Cross-Account IAM Role kết hợp sử dụng External ID  
D. Tạo IAM Access Key và gửi qua email cho vendor  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Cross-Account IAM Role** cho phép cấp quyền truy cập tạm thời an toàn mà không cần tạo IAM User hay chia sẻ thông tin xác thực dài hạn (long-term credentials).
- Vendor sẽ dùng AWS STS API `AssumeRole` để nhận các thông tin xác thực tạm thời có thời hạn ngắn (ví dụ 1 giờ).
- **External ID (Mã định danh bên ngoài)** là yếu tố bắt buộc khi cấp quyền cho bên thứ ba để phòng ngừa triệt để vấn đề bảo mật **"Confused Deputy Problem"** (ngăn chặn kẻ xấu lợi dụng tài khoản vendor để tấn công vào tài nguyên của công ty bạn).

**Tài liệu tham khảo:** Cross-Account Access, External ID, Confused Deputy Problem, IAM Roles
</details>

---

### Câu hỏi 15
Một công ty cần triển khai và tự động gia hạn (auto-renew) các chứng chỉ bảo mật SSL/TLS cho các Application Load Balancer mà không cần can thiệp thủ công. Họ nên sử dụng dịch vụ nào?

A. AWS Certificate Manager (ACM)  
B. AWS Secrets Manager  
C. AWS KMS  
D. IAM Server Certificates  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Certificate Manager (ACM)** cho phép yêu cầu, cấp phát và quản lý các chứng chỉ số SSL/TLS công khai hoàn toàn **miễn phí**.
- Hỗ trợ cơ chế **Tự động gia hạn (Automatic Renewal)** và tự động cập nhật chứng chỉ mới lên Application Load Balancer, CloudFront hoặc API Gateway mà không gây ra bất kỳ gián đoạn dịch vụ nào.
- Phương thức xác thực tên miền khuyến nghị là **DNS Validation** (tạo bản ghi CNAME trong Route 53).

**Tài liệu tham khảo:** AWS Certificate Manager, SSL/TLS Certificates, Automatic Renewal
</details>

---

### Câu hỏi 16
Một tập đoàn muốn quản lý tập trung và tự động áp dụng đồng bộ các quy tắc tường lửa (Firewall Rules, WAF Rules, Security Groups) xuyên suốt hàng trăm tài khoản AWS và các VPC khác nhau. Dịch vụ nào nên được sử dụng?

A. Security Groups  
B. Network ACLs  
C. AWS Firewall Manager  
D. AWS WAF  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **AWS Firewall Manager** là dịch vụ quản trị an ninh tập trung dành cho tổ chức:
  - Yêu cầu môi trường quản trị đa tài khoản với **AWS Organizations** và bật **AWS Config**.
  - Cho phép cấu hình các chính sách bảo mật tập trung cho: AWS WAF, AWS Shield Advanced, VPC Security Groups, AWS Network Firewall, và Route 53 Resolver DNS Firewall.
  - Khi một tài khoản mới gia nhập tổ chức hoặc một tài nguyên mới (ALB, VPC) được tạo, Firewall Manager sẽ **tự động áp dụng** các chính sách bảo mật mà không cần cấu hình thủ công.

**Tài liệu tham khảo:** AWS Firewall Manager, Centralized Security Management
</details>

---

### Câu hỏi 17
Một lập trình viên vô tình commit nhầm tập tin chứa AWS Access Key và Secret Key lên một kho mã nguồn công khai (Public GitHub Repository). Đâu là BA hành động cần được thực hiện NGAY LẬP TỨC? (Chọn BA đáp án)

A. Đổi mật khẩu của IAM User đó  
B. Vô hiệu hóa (Deactivate) và xóa các Access Key bị lộ ngay lập tức  
C. Kiểm tra nhật ký CloudTrail để rà soát các hoạt động gọi API trái phép  
D. Bật tính năng xác thực đa yếu tố (MFA) cho tài khoản  
E. Tạo một Access Key mới thay thế trước khi xóa Access Key cũ để duy trì hoạt động của ứng dụng  
F. Kiểm tra AWS Personal Health Dashboard  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B, C, E**

**Giải thích:**
Quy trình ứng phó sự cố lộ Access Key khẩn cấp:
1. **Vô hiệu hóa (Deactivate) Access Key bị lộ ngay lập tức (B)** để ngăn chặn kẻ tấn công tiếp tục sử dụng khóa đó gọi API.
2. **Kiểm tra CloudTrail Logs (C)**: Tra cứu toàn bộ các sự kiện gọi API gắn liền với Access Key đó trong khoảng thời gian vừa qua để xác định phạm vi tổn hại (kẻ xấu đã tạo thêm user, mở port, khởi tạo máy ảo đào coin, hay tải trộm dữ liệu?).
3. **Tạo Access Key mới cập nhật vào ứng dụng rồi xóa bỏ hoàn toàn Access Key cũ (E)** để ứng dụng sản xuất tiếp tục hoạt động mà không bị gián đoạn.
- Mật khẩu đăng nhập Web Console (A) và Access Key là 2 cơ chế độc lập, đổi mật khẩu không vô hiệu hóa được Access Key.

**Tài liệu tham khảo:** Incident Response, Credential Exposure, CloudTrail Analysis
</details>

---

### Câu hỏi 18
Một công ty muốn đảm bảo dữ liệu truyền tải giữa Trung tâm Dữ liệu on-premises và môi trường đám mây AWS luôn được mã hóa mặc định trên đường truyền (Encryption in Transit). Lựa chọn kết nối nào cung cấp tính năng mã hóa mặc định mà không cần cấu hình thêm?

A. AWS Direct Connect  
B. AWS Site-to-Site VPN  
C. Internet Gateway  
D. AWS PrivateLink  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Site-to-Site VPN** thiết lập các tunnel bảo mật sử dụng giao thức **IPsec** qua mạng Internet. Mọi luồng dữ liệu truyền tải đều được **mã hóa mặc định bằng chuẩn AES-256** trước khi rời khỏi gateway.
- AWS Direct Connect cung cấp đường truyền cáp vật lý riêng biệt nhưng **mặc định không mã hóa dữ liệu** (nếu muốn mã hóa trên Direct Connect, phải cấu hình thêm MACsec hoặc thiết lập VPN chạy bên trên Direct Connect).

**Tài liệu tham khảo:** Site-to-Site VPN, Direct Connect, Encryption in Transit
</details>

---

### Câu hỏi 19
Một công ty muốn đảm bảo rằng các EC2 instance chỉ được phép khởi chạy bên trong các VPC và Subnet đã được phê duyệt an ninh. Làm cách nào để thực thi chính sách này ở cấp độ tổ chức một cách chắc chắn nhất?

A. Dùng điều kiện kiểm tra VPC ID trong IAM Policy của từng user  
B. Sử dụng Service Control Policy (SCP) trong AWS Organizations  
C. Dùng AWS Config rule  
D. Thiết lập các quy tắc trong Security Group  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Service Control Policy (SCP)** là cơ chế phòng ngừa tối cao của AWS Organizations.
- Tạo một SCP với điều kiện `StringNotEquals` trên khóa điều kiện `ec2:Vpc` hoặc `ec2:Subnet`, kết hợp với lệnh `Deny` cho quyền `ec2:RunInstances`.
- Khi áp dụng SCP này, bất kỳ nỗ lực khởi chạy máy ảo nào ngoài các VPC/Subnet được chỉ định đều sẽ bị AWS từ chối ngay lập tức, và quyền này không thể bị ghi đè bởi bất kỳ tài khoản thành viên nào.

**Tài liệu tham khảo:** Service Control Policies, VPC Restrictions, EC2 Launch Controls
</details>

---

### Câu hỏi 20
Một công ty cần giám sát và tự động ứng phó ngay lập tức với các hành vi gọi API bất thường có dấu hiệu rò rỉ hoặc chiếm đoạt thông tin xác thực (Compromised Credentials). Sự kết hợp dịch vụ nào mang lại hiệu quả cao nhất?

A. CloudTrail + CloudWatch Logs  
B. Amazon GuardDuty + Amazon EventBridge + AWS Lambda  
C. AWS Config + Amazon SNS  
D. Amazon Inspector + AWS Security Hub  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon GuardDuty**: Tự động áp dụng Machine Learning để phân tích các cuộc gọi API từ CloudTrail và phát hiện các mẫu hành vi bất thường (ví dụ: `UnauthorizedAccess:IAMUser/MaliciousIPCaller` - tài khoản gọi API từ một địa chỉ IP độc hại đã biết).
- **Amazon EventBridge**: Bắt các sự kiện cảnh báo có mức độ nghiêm trọng cao từ GuardDuty theo thời gian thực.
- **AWS Lambda**: Hàm xử lý tự động được kích hoạt ngay lập tức để thực hiện các biện pháp ứng phó: vô hiệu hóa Access Key, gắn Deny-all policy vào user, cách ly máy ảo và gửi cảnh báo khẩn cấp tới đội SOC.

**Tài liệu tham khảo:** GuardDuty, Automated Incident Response, EventBridge, Security Automation
</details>

---

### Câu hỏi 21
Một công ty cần cung cấp cho các đơn vị kiểm toán quyền truy cập vào các báo cáo tuân thủ (SOC 1/2/3, ISO, PCI DSS) và các thỏa thuận pháp lý của chính bản thân hạ tầng AWS. Họ nên sử dụng dịch vụ AWS nào?

A. AWS Artifact  
B. AWS Audit Manager  
C. AWS Config  
D. AWS Security Hub  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Artifact** là cổng thông tin tự phục vụ (Self-service Portal) cung cấp quyền truy cập theo yêu cầu vào các tài liệu tuân thủ, chứng nhận bảo mật và thỏa thuận bảo mật (ví dụ: BAA cho HIPAA) của AWS và các nhà cung cấp trên AWS Marketplace.
- AWS Audit Manager dùng để thu thập bằng chứng kiểm toán cho chính ứng dụng của khách hàng, chứ không phải nơi tải các chứng chỉ tuân thủ của AWS.

**Tài liệu tham khảo:** AWS Artifact, Compliance Reports
</details>

---

### Câu hỏi 22
Một đội ngũ an ninh muốn tự động hóa việc thu thập bằng chứng kiểm toán liên tục nhằm đối chiếu với các khung tiêu chuẩn bảo mật như PCI DSS và HIPAA cho các tài nguyên đang chạy trên AWS. Dịch vụ nào nên được sử dụng?

A. AWS Audit Manager  
B. AWS Artifact  
C. AWS Config  
D. AWS Security Hub  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Audit Manager** tự động hóa việc thu thập bằng chứng kiểm toán một cách liên tục, giúp đơn giản hóa việc đánh giá mức độ tuân thủ rủi ro theo các khung tiêu chuẩn (PCI-DSS, HIPAA, SOC 2, NIST...).
- Tự động chuyển đổi các tài nguyên và cấu hình AWS thành các bằng chứng có thể kiểm chứng được cho kiểm toán viên.

**Tài liệu tham khảo:** AWS Audit Manager, Compliance Automation
</details>

---

### Câu hỏi 23
Một công ty cần sử dụng và quản lý các thiết bị phần cứng bảo mật chuyên dụng (Hardware Security Modules - HSMs) dành riêng cho họ (Single-tenant) để thực hiện các phép toán mã hóa trên đám mây AWS nhằm đáp ứng tiêu chuẩn nghiêm ngặt FIPS 140-3 Level 3. Họ nên sử dụng dịch vụ nào?

A. AWS CloudHSM  
B. AWS KMS  
C. AWS Secrets Manager  
D. Amazon Macie  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS CloudHSM** cung cấp thiết bị phần cứng mã hóa chuyên dụng (Dedicated HSM), hoạt động theo mô hình Single-tenant trực tiếp bên trong VPC của khách hàng.
- Khách hàng có toàn quyền sở hữu và kiểm soát các khóa mã hóa mà nhân viên AWS hoàn toàn không thể can thiệp hay nhìn thấy.
- AWS KMS là dịch vụ mã hóa dùng chung hạ tầng (Multi-tenant) do AWS quản lý.

**Tài liệu tham khảo:** AWS CloudHSM, Hardware Security Modules
</details>

---

### Câu hỏi 24
Một chuyên viên phân tích an ninh cần điều tra một sự cố bảo mật bằng cách phân tích và trực quan hóa các mối quan hệ giữa các tài nguyên AWS và các hoạt động đáng ngờ theo dòng thời gian để tìm nguyên nhân gốc rễ. Họ nên sử dụng dịch vụ nào?

A. Amazon Detective  
B. AWS Security Hub  
C. Amazon GuardDuty  
D. AWS Config  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **Amazon Detective** tự động thu thập và xử lý dữ liệu nhật ký từ VPC Flow Logs, AWS CloudTrail và Amazon GuardDuty để xây dựng một đồ thị tương tác (interactive graph).
- Giúp chuyên viên an ninh nhanh chóng trực quan hóa, phân tích các mối liên hệ và xác định nguyên nhân gốc rễ (Root Cause Analysis) của các sự cố an ninh mà không cần tự viết các câu lệnh truy vấn phức tạp.

**Tài liệu tham khảo:** Amazon Detective, Security Investigation
</details>

---

### Câu hỏi 25
Một doanh nghiệp muốn tích hợp xác thực tài khoản Microsoft Active Directory hiện có của họ cho các ứng dụng và máy chủ chạy trên môi trường AWS. Dịch vụ nào nên được sử dụng?

A. AWS Directory Service  
B. AWS IAM  
C. AWS SSO  
D. Amazon Cognito  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Directory Service** (bao gồm AWS Managed Microsoft AD và AD Connector) cho phép kết nối hoặc triển khai một Microsoft Active Directory được quản lý hoàn toàn trên AWS.
- Giúp các máy ảo EC2 Windows, Amazon RDS for SQL Server, Amazon WorkSpaces, và ứng dụng doanh nghiệp có thể xác thực trực tiếp qua tài khoản miền Active Directory.

**Tài liệu tham khảo:** AWS Directory Service, Managed Microsoft AD
</details>

---

## Tổng kết Chương Bảo Mật và Tuân Thủ (Security)

**Tổng số câu hỏi**: 25  
**Các chủ đề đã bao phủ**:
- AWS KMS (Customer Managed Keys, Envelope Encryption, Key Rotation, S3 SSE)
- AWS Secrets Manager (Tự động xoay vòng mật khẩu DB)
- AWS CloudTrail (Organization Trail, S3 Glacier Lifecycle, Log Integrity)
- Amazon GuardDuty (Phát hiện đe dọa bằng ML)
- AWS Config (Giám sát tuân thủ cấu hình, Auto-remediation)
- AWS Security Hub (Bảng điều khiển an ninh trung tâm, Chuẩn CIS/PCI)
- Amazon Macie (Phát hiện dữ liệu PII/nhạy cảm trên S3)
- IAM Access Analyzer (Phát hiện quyền chia sẻ ngoài, phân tích Least Privilege)
- AWS WAF (Tường lửa web Layer 7, SQLi, XSS, Rate-limiting)
- AWS Shield Standard & Advanced (Chống DDoS L3/L4/L7, Bảo vệ chi phí)
- Amazon Inspector (Rà quét lỗ hổng CVE trên EC2, ECR, Lambda)
- Service Control Policies (SCPs phòng ngừa cấp Organization)
- S3 Object Lock (Compliance Mode WORM cho pháp lý)
- Cross-Account IAM Role & External ID (Chống Confused Deputy)
- AWS Certificate Manager (Cấp và tự động gia hạn SSL/TLS)
- AWS Firewall Manager (Quản trị chính sách tường lửa đa tài khoản)
- Ứng phó sự cố khẩn cấp khi lộ Access Key
- Site-to-Site VPN (Mã hóa đường truyền IPsec mặc định)
- Tự động hóa ứng phó an ninh (GuardDuty + EventBridge + Lambda)
- AWS Artifact & AWS Audit Manager (Báo cáo và bằng chứng kiểm toán)
- AWS CloudHSM (Phần cứng HSM chuyên dụng Single-tenant)
- Amazon Detective (Trực quan hóa điều tra sự cố)
- AWS Directory Service (Tích hợp Microsoft Active Directory)
