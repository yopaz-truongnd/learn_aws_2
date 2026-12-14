# Module 07: Bảo Mật Và Tuân Thủ (Security & Compliance)

## Tổng Quan
Bảo mật là nền móng của kiến trúc giải pháp AWS. Module này trình bày mã hoá, giám sát, tuân thủ và các dịch vụ bảo mật.

## Mục Tiêu Học Tập
- Triển khai mã hoá bằng KMS và CloudHSM
- Bảo vệ ứng dụng bằng WAF, Shield và GuardDuty
- Quản lý secret bằng Secrets Manager và Parameter Store
- Hiểu các dịch vụ tuân thủ và quản trị của AWS
- Áp dụng best practice bảo mật

---

## 1. AWS KMS (Key Management Service)

### KMS là gì?
- **Dịch vụ được quản lý** để tạo và kiểm soát khoá mã hoá
- Tích hợp với hầu hết dịch vụ AWS
- Được chứng nhận **FIPS 140-3 Level 3** (nâng từ 140-2 Level 2 vào tháng 5/2023; FIPS 140-3 từ tháng 2/2025)
- Kiểm toán bằng CloudTrail
- **Dịch vụ cấp Region**

### Loại khoá trong KMS

**Khoá đối xứng (Symmetric, AES-256)**
- **Một khoá** dùng cho cả mã hoá và giải mã
- Các dịch vụ AWS dùng CMK đối xứng
- **Không bao giờ lấy được bản thân khoá** (phải gọi KMS API)
- Trường hợp phổ biến nhất

**Khoá bất đối xứng (Asymmetric, RSA & ECC)**
- **Public key** (tải về được) và **private key** (không truy cập được)
- Dùng để mã hoá/giải mã hoặc ký/xác minh
- Public key tải về được
- Trường hợp dùng: mã hoá bên ngoài AWS, người dùng không gọi được KMS API

### KMS Key

**AWS Managed Key**
- Miễn phí
- Tự động xoay vòng mỗi 1 năm
- Định dạng: `aws/tên-dịch-vụ` (ví dụ `aws/s3`)

**Customer Managed Key**
- **$1/tháng**
- Xoay vòng: tuỳ chọn, tự động hằng năm (khuyến nghị)
- Bật/tắt được
- Toàn quyền với key policy

**AWS Owned Key**
- AWS dùng chung cho nhiều tài khoản
- Bạn không thấy và không quản lý
- Miễn phí

**Khoá CloudHSM (Custom Key Store)**
- Khoá lưu trong CloudHSM cluster
- Đắt hơn

### Key Policy

Key policy mặc định:
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "Enable IAM User Permissions",
    "Effect": "Allow",
    "Principal": {"AWS": "arn:aws:iam::ACCOUNT-ID:root"},
    "Action": "kms:*",
    "Resource": "*"
  }]
}
```

### Thao tác với KMS

**Mã hoá**:
- `Encrypt`: mã hoá tối đa 4 KB dữ liệu
- `GenerateDataKey`: sinh data key cho envelope encryption
- `GenerateDataKeyWithoutPlaintext`: sinh data key đã mã hoá

**Giải mã**:
- `Decrypt`: giải mã ciphertext
- Phải có quyền trong key policy

**Xoay vòng (rotation)**:
- Tự động: hằng năm với customer managed key
- Thủ công: tạo khoá mới rồi cập nhật alias

**Giới hạn**:
- **Số request mỗi giây**: 5.500 (dùng chung giữa các thao tác)
- **10.000 hoặc 30.000** ở một số Region
- Xin tăng quota được
- Dùng data key caching để giảm số lời gọi API

### Envelope Encryption (mã hoá phong bì)
- Mã hoá dữ liệu bằng **Data Key**
- Mã hoá Data Key bằng **Master Key** (trong KMS)
- Giảm tải mạng (file lớn được mã hoá tại chỗ)
- Dùng API `GenerateDataKey`

---

## 2. AWS CloudHSM

### CloudHSM là gì?
- **Hardware Security Module** (thiết bị bảo mật phần cứng) trên AWS
- Đạt **FIPS 140-3 Level 3**
- **Bạn tự quản lý khoá hoàn toàn**
- Chạy trong VPC của bạn
- **Chống can thiệp vật lý, single-tenant (dành riêng một khách hàng)**

### CloudHSM và KMS

| Tính năng | KMS | CloudHSM |
|-----------|-----|----------|
| **Tenancy** | Multi-tenant (dùng chung) | Single-tenant (riêng) |
| **Quản lý khoá** | AWS quản lý | Bạn quản lý |
| **Chứng nhận FIPS** | FIPS 140-3 Level 3 (từ 2023/2025) | FIPS 140-3 Level 3 |
| **Điểm khác biệt chính** | Dùng chung, AWS quản lý | Riêng, khách hàng quản lý |
| **Loại khoá** | Đối xứng + bất đối xứng | Đối xứng + bất đối xứng |
| **Giá** | Theo lời gọi API + khoá | Theo giờ (cluster) |
| **Tích hợp** | Tích hợp sẵn với AWS | Tích hợp hạn chế |
| **Sẵn sàng cao** | Tự động | Thủ công (cluster nhiều AZ) |

### Trường hợp dùng CloudHSM
- **Yêu cầu tuân thủ single-tenant**: workload bị quản lý chặt, cần HSM riêng
- **Toàn quyền** với khoá
- **Tự quản lý khoá theo cách riêng**
- SSL/TLS offload
- Oracle TDE (Transparent Data Encryption)

---

## 3. AWS Secrets Manager

### Secrets Manager là gì?
- Lưu, lấy và xoay vòng **secret** (mật khẩu, API key)
- **Tự động xoay vòng** secret
- Tích hợp với RDS, Redshift, DocumentDB
- **Mã hoá** bằng KMS
- **$0.40 mỗi secret/tháng** + phí gọi API

### Secrets Manager và Parameter Store

| Tính năng | Secrets Manager | Parameter Store |
|-----------|----------------|-----------------|
| **Giá** | $0.40/secret/tháng | Miễn phí (Standard), $0.05/advanced |
| **Rotation** | Tự động (Lambda) | Thủ công |
| **Tích hợp** | RDS, Redshift, DocumentDB | Hạn chế |
| **Kích thước secret** | 64 KB | 4 KB (Standard), 8 KB (Advanced) |
| **Mã hoá** | Bắt buộc (KMS) | Tuỳ chọn |
| **Trường hợp dùng** | Thông tin đăng nhập database | Cấu hình ứng dụng |

### Xoay vòng secret
- **Tự động xoay vòng**:
  - RDS MySQL/PostgreSQL/Aurora
  - Redshift
  - DocumentDB
- **Lambda function** thực hiện việc xoay vòng
- Chu kỳ: 30, 60, 90 ngày hoặc tự đặt

---

## 4. SSM Parameter Store

### Parameter Store là gì?
- **Nơi lưu an toàn** cho cấu hình và secret
- Mã hoá tuỳ chọn bằng KMS
- **Serverless, mở rộng tốt**
- Theo dõi phiên bản
- Tích hợp với CloudFormation

### Các tier của parameter

| Tính năng | Standard | Advanced |
|-----------|----------|----------|
| **Giá** | Miễn phí | $0.05/parameter/tháng |
| **Số parameter** | 10.000 | 100.000+ |
| **Kích thước tối đa** | 4 KB | 8 KB |
| **Policy** | Không | Có (hết hạn, thông báo) |
| **Throughput** | Thấp hơn | Cao hơn |

### Parameter Policy (chỉ Advanced)
- **Expiration**: xoá parameter sau một ngày định trước
- **ExpirationNotification**: phát sự kiện EventBridge trước khi hết hạn
- **NoChangeNotification**: phát sự kiện nếu không được thay đổi

---

## 5. AWS Certificate Manager (ACM)

### ACM là gì?
- Cấp, quản lý, triển khai **chứng chỉ SSL/TLS**
- **Miễn phí** với chứng chỉ public
- **Tự động gia hạn**
- Tích hợp với: ELB, CloudFront, API Gateway
- Không dùng trực tiếp cho EC2 (phải dùng IAM hoặc cài thủ công)

### Tính năng của ACM
- **Public Certificate**:
  - Miễn phí
  - Tự gia hạn
  - Xác thực tên miền (email hoặc DNS)
- **Private Certificate**:
  - Cho ứng dụng nội bộ
  - Cần AWS Private Certificate Authority
  - **$400/tháng** cho Private CA
- **Import Certificate**:
  - Chứng chỉ của bên thứ ba
  - Gia hạn thủ công

---

## 6. AWS WAF (Web Application Firewall)

### WAF là gì?
- Bảo vệ ứng dụng web trước **các kiểu tấn công phổ biến**
- Triển khai trên: **CloudFront, ALB, API Gateway, AppSync**
- Định nghĩa **Web ACL** (Access Control List)

### Rule của WAF
- **IP Set**: chặn/cho phép IP (tối đa 10.000)
- **HTTP header, HTTP body, chuỗi URI**
- **Giới hạn kích thước** (ví dụ > 5 KB)
- **Geo-match**: chặn theo quốc gia
- **Rate-based rule**: chống DDoS (ví dụ > 2.000 request trong 5 phút)

### Managed Rule
- **AWS Managed Rule**: miễn phí
- **AWS Marketplace Rule**: từ bên thứ ba
- Có rule group cho:
  - OWASP Top 10
  - SQL injection
  - Cross-Site Scripting (XSS)
  - Các input độc hại đã biết

### Trường hợp dùng WAF
- Chống **SQL Injection**
- Chống **Cross-Site Scripting (XSS)**
- **Giới hạn tần suất (rate limiting)** / chống DDoS
- **Chặn theo địa lý**
- **Chặn user agent cụ thể**

---

## 7. AWS Shield

### AWS Shield là gì?
- Dịch vụ **chống DDoS**

### Shield Standard
- **Miễn phí** cho mọi khách hàng AWS
- Chống các tấn công layer 3/4 phổ biến
- Bảo vệ: CloudFront, Route 53, Global Accelerator

### Shield Advanced
- **$3.000/tháng cho mỗi organization**
- Chống DDoS nâng cao
- **Đội ứng cứu DDoS (DRT) 24/7**
- **Bảo vệ chi phí**: hoàn phí scale phát sinh do DDoS
- Bảo vệ: EC2, ELB, CloudFront, Global Accelerator, Route 53
- Phân tích và báo cáo tấn công chi tiết

---

## 8. AWS Firewall Manager

### Firewall Manager là gì?
- **Quản lý tập trung rule bảo mật** trên nhiều tài khoản
- Yêu cầu có **AWS Organizations**
- Quản lý:
  - Rule của WAF
  - Shield Advanced
  - Security Group
  - Network Firewall
  - Route 53 Resolver DNS Firewall

### Lợi ích của Firewall Manager
- Áp chính sách bảo mật cho toàn tổ chức
- Tự động khắc phục tài nguyên không tuân thủ
- Quản lý tập trung

---

## 9. Amazon GuardDuty

### GuardDuty là gì?
- **Phát hiện mối đe doạ thông minh**
- Dùng machine learning để phát hiện bất thường
- **Dùng thử miễn phí 30 ngày**
- Dữ liệu đầu vào:
  - Log sự kiện CloudTrail
  - VPC Flow Logs
  - Log DNS
  - Tuỳ chọn: Kubernetes Audit Logs, RDS Login Events

### Phát hiện (finding) của GuardDuty
- **Đào tiền mã hoá**
- **Lời gọi API bất thường**
- **Triển khai trái phép**
- **Instance bị xâm nhập**
- Kẻ tấn công đang **do thám**

### Tích hợp của GuardDuty
- **EventBridge**: tự động khắc phục
- **SNS**: gửi thông báo
- **Lambda**: hành động tuỳ biến
- **Detective**: điều tra sâu

---

## 10. Amazon Inspector

### Inspector là gì?
- **Đánh giá bảo mật tự động**
- Cho **EC2 instance, container image, Lambda function**
- Kiểm tra:
  - **Lỗ hổng** (CVE)
  - **Phơi lộ mạng**
  - **Lệch so với best practice**

### Tính năng của Inspector
- Quét liên tục khi instance đang chạy
- Phát hiện kèm **điểm rủi ro**
- Tích hợp với **Systems Manager**
- Báo cáo gửi về **Security Hub**

### Inspector và GuardDuty
- **Inspector**: lỗ hổng, lỗi cấu hình
- **GuardDuty**: hoạt động độc hại, mối đe doạ

---

## 11. Amazon Macie

### Macie là gì?
- Dịch vụ **bảo mật dữ liệu** và **quyền riêng tư**
- Tìm và bảo vệ **dữ liệu nhạy cảm trong S3**
- Dùng machine learning và so khớp mẫu
- Nhận diện:
  - **PII** (thông tin định danh cá nhân)
  - **Dữ liệu tài chính**
  - **Thông tin đăng nhập**

### Trường hợp dùng Macie
- Tuân thủ GDPR
- Tuân thủ PCI-DSS
- Chống thất thoát dữ liệu
- Kiểm toán bảo mật S3 bucket

---

## 12. AWS Security Hub

### Security Hub là gì?
- **Quản lý bảo mật tập trung**
- Tổng hợp phát hiện từ:
  - GuardDuty
  - Inspector
  - Macie
  - IAM Access Analyzer
  - Systems Manager
  - Firewall Manager
  - Giải pháp của đối tác
- **Chuẩn bảo mật**: CIS, PCI-DSS, AWS best practice
- **Tự động khắc phục** bằng EventBridge + Lambda

---

## 13. Amazon Detective

### Detective là gì?
- **Phân tích và điều tra** sự cố bảo mật
- Tự động thu thập log:
  - VPC Flow Logs
  - CloudTrail
  - Phát hiện của GuardDuty
- Dùng **machine learning** và **trực quan hoá**
- Phân tích nguyên nhân gốc
- Phối hợp với GuardDuty

---

## 14. AWS Audit Manager

### Audit Manager là gì?
- **Kiểm toán liên tục** phục vụ tuân thủ
- Tự động thu thập bằng chứng
- **Framework có sẵn**: HIPAA, GDPR, PCI-DSS, SOC 2
- Tạo báo cáo sẵn sàng cho kiểm toán

---

## 15. AWS Config

### AWS Config là gì?
- Ghi lại **thay đổi cấu hình** theo thời gian
- **Kiểm toán tuân thủ**
- **Lịch sử cấu hình** và **theo dõi thay đổi**
- KHÔNG ngăn được thay đổi (dùng Config Rule + remediation)

### AWS Config Rule
- Đánh giá tài nguyên có tuân thủ không
- **AWS Managed Rule** hoặc **Custom Rule** (Lambda)
- Kích hoạt được **tự động khắc phục** (SSM Automation Document)

### Config và CloudTrail
- **Config**: tài nguyên trông ra sao, cấu hình đã đổi gì
- **CloudTrail**: ai đã gọi API nào

---

## 16. AWS Systems Manager

### Session Manager
- **Truy cập shell an toàn** vào EC2 và server on-premises
- **Không cần SSH key, bastion host hay mở port**
- Log phiên gửi về S3 hoặc CloudWatch Logs
- Kiểm soát truy cập bằng quyền IAM

### Patch Manager
- Tự động vá EC2 instance và server on-premises
- Vá theo lịch
- Quét tuân thủ

### Parameter Store
- (Đã trình bày ở trên)

### Systems Manager Automation
- Tự động hoá việc bảo trì thường gặp
- Đơn giản hoá tác vụ phức tạp
- Tích hợp với Config để khắc phục

---

## 17. AWS Trusted Advisor

### Trusted Advisor là gì?
- **Khuyến nghị theo best practice**
- Năm nhóm:
  1. **Cost Optimization** (tối ưu chi phí)
  2. **Performance** (hiệu năng)
  3. **Security** (bảo mật)
  4. **Fault Tolerance** (chịu lỗi)
  5. **Service Limits** (hạn mức dịch vụ)

### Các kiểm tra của Trusted Advisor
**Gói Basic/Developer Support**:
- 7 kiểm tra cốt lõi (quyền S3 bucket, Security Group, việc dùng IAM, MFA cho root, EBS snapshot, RDS snapshot, Service Limits)

**Gói Business/Enterprise Support**:
- Toàn bộ kiểm tra
- Tích hợp CloudWatch
- Truy cập bằng API

---

## Best Practice Bảo Mật

### Bảo vệ dữ liệu
- ✅ Mã hoá dữ liệu khi lưu trữ (KMS, CloudHSM)
- ✅ Mã hoá dữ liệu khi truyền (TLS/SSL)
- ✅ Dùng VPC endpoint để gọi dịch vụ AWS
- ✅ Bật S3 versioning và MFA Delete
- ✅ Dùng S3 Object Lock cho yêu cầu tuân thủ

### Quản lý định danh và truy cập
- ✅ Dùng IAM role thay cho access key
- ✅ Bật MFA cho user đặc quyền
- ✅ Áp dụng quyền tối thiểu
- ✅ Dùng IAM Access Analyzer
- ✅ Đổi thông tin xác thực định kỳ

### Bảo vệ hạ tầng
- ✅ Dùng security group làm firewall
- ✅ Dùng NACL để bảo vệ ở cấp subnet
- ✅ Dùng WAF cho ứng dụng web
- ✅ Bật AWS Shield chống DDoS
- ✅ Đặt tài nguyên backend trong private subnet

### Phát hiện
- ✅ Bật CloudTrail ở mọi Region
- ✅ Bật GuardDuty để phát hiện mối đe doạ
- ✅ Dùng Config để giám sát tuân thủ
- ✅ Tập trung log về CloudWatch
- ✅ Bật VPC Flow Logs

### Ứng phó sự cố
- ✅ Tự động phản ứng bằng EventBridge + Lambda
- ✅ Dùng Security Hub để gom phát hiện về một chỗ
- ✅ Có chiến lược sao lưu và phục hồi
- ✅ Viết quy trình ứng phó sự cố

---

## Câu Hỏi Luyện Tập

1. **Dịch vụ nào cung cấp HSM riêng (single-tenant) để bạn tự quản lý khoá hoàn toàn?**
   - A. KMS
   - B. CloudHSM
   - C. Secrets Manager
   - D. Certificate Manager
   
   **Đáp án**: B
   
   *(Lưu ý: từ tháng 5/2023, HSM của KMS cũng đạt FIPS 140-2/140-3 Level 3. Mức FIPS không còn là điểm khác biệt, mà là single-tenant và toàn quyền với khoá.)*

2. **Dịch vụ AWS nào tự động xoay vòng thông tin đăng nhập database?**
   - A. KMS
   - B. Parameter Store
   - C. Secrets Manager
   - D. IAM
   
   **Đáp án**: C

3. **Dịch vụ nào phát hiện triển khai trái phép và đào tiền mã hoá?**
   - A. Inspector
   - B. GuardDuty
   - C. Macie
   - D. Detective
   
   **Đáp án**: B

4. **Shield Standard và Shield Advanced khác nhau thế nào?**
   - A. Standard miễn phí, Advanced $3.000/tháng
   - B. Standard chỉ cho CloudFront, Advanced cho mọi dịch vụ
   - C. Standard cho layer 3/4, Advanced cho layer 7
   - D. Không khác nhau
   
   **Đáp án**: A

---

## Bài Thực Hành

### Lab 1: Mã hoá bằng KMS
1. Tạo customer managed KMS key
2. Mã hoá S3 bucket bằng KMS
3. Upload file
4. Bật tự động xoay vòng khoá
5. Xem log CloudTrail về các thao tác KMS

### Lab 2: Secrets Manager
1. Tạo secret cho mật khẩu database RDS
2. Cấu hình tự động xoay vòng
3. Tham chiếu secret trong ứng dụng
4. Kiểm tra việc xoay vòng

### Lab 3: GuardDuty
1. Bật GuardDuty
2. Sinh finding mẫu
3. Tạo EventBridge rule cho finding
4. Gửi thông báo tới SNS

### Lab 4: WAF
1. Tạo Web ACL
2. Thêm rate-based rule
3. Thêm rule chặn theo địa lý
4. Gắn vào ALB
5. Kiểm tra các rule

---

## Điểm Cần Nhớ

✅ KMS quản lý khoá mã hoá (FIPS 140-3 Level 3), CloudHSM cho HSM riêng với toàn quyền khoá  
✅ Secrets Manager để tự động xoay vòng thông tin đăng nhập database  
✅ Parameter Store cho cấu hình ứng dụng (rẻ hơn Secrets Manager)  
✅ WAF chống SQL injection, XSS, giới hạn tần suất  
✅ Shield Standard (miễn phí) cho layer 3/4, Shield Advanced ($3.000/tháng) cho bảo vệ nâng cao  
✅ GuardDuty phát hiện mối đe doạ, Inspector tìm lỗ hổng  
✅ Macie tìm dữ liệu nhạy cảm trong S3  
✅ Security Hub gom phát hiện bảo mật từ nhiều dịch vụ  
✅ Luôn mã hoá dữ liệu nhạy cảm khi lưu trữ và khi truyền  
✅ Dùng CloudTrail để ghi log API, Config để theo dõi cấu hình tài nguyên  

---

## Tài Liệu Bổ Sung

- [AWS Security Best Practices](https://aws.amazon.com/security/best-practices/)
- [AWS KMS Documentation](https://docs.aws.amazon.com/kms/)
- [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/)
- [GuardDuty User Guide](https://docs.aws.amazon.com/guardduty/)

---

**Module trước**: [Module 06: Networking & Content Delivery](../06-Networking/README.md)  
**Module tiếp theo**: [Module 08: Application Integration](../08-Application-Integration/README.md)
