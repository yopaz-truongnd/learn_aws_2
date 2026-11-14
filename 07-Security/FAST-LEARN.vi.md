# ⚡ Học Nhanh - Bảo Mật và Tuân Thủ (Security & Compliance)

> **Thời gian hoàn thành**: 60-75 phút | **Trọng số bài thi**: ~20-25%

## 🎯 Các Khái Niệm Bắt Buộc Phải Biết (5 Phút)

### Bộ Lựa Chọn Dịch Vụ Bảo Mật (KSS-WCGI)
```
KHÓA MÃ HÓA? → AWS KMS (Key Management Service)
MẬT KHẨU / CREDENTIALS? → AWS Secrets Manager
CHỨNG CHỈ SSL/TLS? → AWS ACM (Certificate Manager)
TƯỜNG LỬA ỨNG DỤNG? → Security Groups, NACLs, AWS WAF
CHỐNG TẤN CÔNG DDOS? → AWS Shield (Standard / Advanced)
KIỂM TOÁN & TUÂN THỦ? → CloudTrail, AWS Config, Inspector
QUẢN LÝ DANH TÍNH? → IAM, Cognito, Directory Service
PHÁT HIỆN ĐE DỌA? → GuardDuty, Macie, Detective
```

**Mẹo ghi nhớ**: *"Keys Secure Secrets, While Controlling Guarding Identity"*

---

## 📊 Bảng Tra Cứu Nhanh

### Ma trận Dịch vụ Mã hóa & Quản lý Thông tin Xác thực
| Dịch vụ | Loại hình | Ca sử dụng chính | Cơ chế quản trị khóa |
|---|---|---|---|
| **AWS KMS** | Khóa mã hóa | Mã hóa tài nguyên trên AWS | AWS quản lý hoặc Khách hàng quản lý |
| **AWS CloudHSM** | Phần cứng chuyên dụng | Tuân thủ quy định phần cứng riêng biệt | Khách hàng sở hữu và quản lý 100% |
| **Secrets Manager** | Xoay vòng mật khẩu | Mật khẩu database, API keys | Tự động xoay vòng qua Lambda |
| **Parameter Store** | Cấu hình & Secret | Cấu hình ứng dụng, chuỗi kết nối | Miễn phí ở Standard Tier |
| **AWS ACM** | Chứng chỉ SSL/TLS | Thiết lập HTTPS/TLS cho web | AWS quản lý, tự động gia hạn |

### Bảng So sánh các Dịch vụ Giám sát & Phát hiện Đe dọa
| Dịch vụ | Nhiệm vụ chính | Đối tượng phát hiện | Mô hình tính phí |
|---|---|---|---|
| **Amazon GuardDuty** | Phát hiện mối đe dọa bằng ML | Hoạt động bất thường, xâm nhập trái phép | Số lượng sự kiện/logs phân tích |
| **Amazon Macie** | Bảo mật dữ liệu S3 bằng ML | Dữ liệu nhạy cảm (PII, thẻ tín dụng) | Dung lượng GB dữ liệu S3 quét |
| **Amazon Inspector** | Đánh giá lỗ hổng bảo mật tự động | Lỗ hổng CVE trên EC2, ECR, Lambda | Số lượng tài nguyên/lần quét |
| **Amazon Detective** | Điều tra chuyên sâu sự cố | Tìm nguyên nhân gốc rễ (Root Cause) | Dung lượng dữ liệu nạp vào phân tích |
| **AWS Security Hub** | Bảng điều khiển an ninh tập trung | Tổng hợp cảnh báo, kiểm tra chuẩn CIS/PCI | Số lần kiểm tra tuân thủ thực hiện |

---

## 🔥 Các Chủ Đề Nóng Thường Gặp Trong Đề Thi

### 1. Phân loại Khóa trong AWS KMS (Cực kỳ quan trọng!)
```
AWS MANAGED KEYS (Khóa do AWS quản lý)
├── Miễn phí hoàn toàn
├── Bắt buộc tự động xoay vòng khóa mỗi năm (yearly auto-rotation)
├── Định dạng tên: aws/service-name (ví dụ: aws/s3, aws/ebs)
└── Ca sử dụng: Mã hóa mặc định cho các dịch vụ AWS

CUSTOMER MANAGED KEYS - CMK (Khóa do khách hàng quản lý)
├── $1/tháng trên mỗi khóa
├── Tùy chọn bật hoặc tắt tính năng tự động xoay vòng khóa (hàng năm)
├── Toàn quyền cấu hình chính sách khóa (Key Policy), bật/tắt/xóa khóa
└── Ca sử dụng: Yêu cầu quản trị phân quyền chặt chẽ, tuân thủ kiểm toán

AWS OWNED KEYS (Khóa thuộc sở hữu của AWS)
├── Miễn phí hoàn toàn
├── Dùng chung hạ tầng cho nhiều tài khoản AWS
├── Khách hàng không nhìn thấy và không thể can thiệp
└── Ca sử dụng: Mã hóa mặc định của DynamoDB
```

**Mẹo nhớ**: *"AMC" = AWS (miễn phí, tự động), Customer (kiểm soát, mất phí), Owned (ẩn)*

---

### 2. Các Trạng Thái Mã Hóa Dữ Liệu
```
MÃ HÓA DỮ LIỆU TẠI CHỖ (Encryption at Rest)
├── Tích hợp AWS KMS cho hầu hết các dịch vụ AWS
├── Amazon S3: Hỗ trợ SSE-S3 (mặc định), SSE-KMS, SSE-C
├── Amazon EBS: Mã hóa ổ đĩa ảo ngay lúc tạo hoặc qua bản sao snapshot
├── Amazon RDS: Bật mã hóa ngay khi khởi tạo instance
└── Amazon DynamoDB: Mã hóa lưu trữ mặc định

MÃ HÓA DỮ LIỆU TRÊN ĐƯỜNG TRUYỀN (Encryption in Transit)
├── Giao thức SSL/TLS (HTTPS)
├── AWS Site-to-Site VPN (Mã hóa qua tunnel IPsec)
├── Kết hợp AWS Direct Connect + VPN
└── Mã hóa phía máy khách (Client-side Encryption) trước khi gửi lên đám mây
```

---

### 3. Bộ Ba WAF, Shield và Firewall Manager
| Dịch vụ | Tầng mạng (OSI) | Mục đích chính | Ca sử dụng tiêu biểu |
|---|---|---|---|
| **AWS WAF** | Tầng ứng dụng (Layer 7) | Tường lửa web lọc request HTTP/HTTPS | Ngăn chặn SQL Injection, XSS, Rate limiting |
| **AWS Shield Standard** | Tầng 3 và Tầng 4 | Chống DDoS hạ tầng mạng | Tích hợp sẵn miễn phí cho mọi tài khoản |
| **AWS Shield Advanced** | Tầng 3, 4 và Tầng 7 | Chống DDoS toàn diện nâng cao | $3,000/tháng, hỗ trợ 24/7 từ đội SRT, bảo vệ tài chính |
| **AWS Firewall Manager** | Đa tầng | Quản trị tập trung chính sách bảo mật | Áp dụng đồng bộ WAF/Shield xuyên suốt AWS Organizations |

---

### 4. So sánh AWS Config vs AWS CloudTrail
| Đặc điểm | AWS CloudTrail | AWS Config |
|---|---|---|
| **Mục đích** | **AI** đã làm gì trên hệ thống? | Tài nguyên có **TUÂN THỦ** đúng chuẩn không? |
| **Theo dõi** | Lịch sử các cuộc gọi API | Lịch sử thay đổi cấu hình tài nguyên |
| **Câu hỏi mẫu** | "Ai đã thực hiện thao tác xóa S3 bucket lúc 2h sáng?" | "S3 bucket này có đang được bật mã hóa KMS hay không?" |
| **Dữ liệu xuất ra** | Các tệp nhật ký sự kiện (Event Logs) | Bản ghi lịch sử và dòng thời gian cấu hình |
| **Tự động sửa lỗi** | Không | Có (Tự động khắc phục qua Systems Manager Automation) |

**Mẹo nhớ**: *"Trail = Vết chân hành động (ai làm gì), Config = Cấu hình tài nguyên (tuân thủ ra sao)"*

---

## 💡 Các Tình Huống Kinh Điển Trong Đề Thi (Common Scenarios)

### Tình huống 1: Mã hóa một ổ đĩa EBS hiện tại đang không được mã hóa
**Câu hỏi**: Có một volume EBS đang chạy chứa dữ liệu quan trọng nhưng chưa được mã hóa. Cần mã hóa volume này như thế nào?  
**✅ ĐÁP ÁN ĐÚNG**: Chụp Snapshot của volume hiện tại $\rightarrow$ Sao chép (Copy) Snapshot đó kèm theo tùy chọn kích hoạt mã hóa KMS $\rightarrow$ Khởi tạo Volume mới từ Snapshot đã mã hóa $\rightarrow$ Gắn vào EC2.

### Tình huống 2: Tự động xoay vòng mật khẩu Database định kỳ 30 ngày
**Câu hỏi**: Công ty yêu cầu mật khẩu kết nối database RDS phải được tự động thay đổi sau mỗi 30 ngày mà không làm gián đoạn ứng dụng.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **AWS Secrets Manager** với tính năng tự động xoay vòng (Automatic Rotation) tích hợp Lambda. *(SSM Parameter Store không hỗ trợ tự động xoay vòng).*

### Tình huống 3: Bảo vệ hệ thống trước các cuộc tấn công DDoS
**Câu hỏi**: Một website thương mại điện tử cần bảo vệ trước tấn công DDoS quy mô lớn:
- **Cơ bản (Miễn phí)**: AWS Shield Standard (được bật tự động).
- **Nâng cao**: Sử dụng kết hợp **AWS CloudFront + Route 53 + AWS WAF + AWS Shield Advanced**.

### Tình huống 4: Cảnh báo khi có hoạt động đăng nhập hoặc gọi API bất thường
**Câu hỏi**: Cần nhận cảnh báo ngay khi phát hiện có hành vi đáng ngờ (như tài khoản bị xâm nhập, máy ảo đào tiền ảo, gọi API từ quốc gia lạ).  
**✅ ĐÁP ÁN ĐÚNG**: Kích hoạt **Amazon GuardDuty**.

### Tình huống 5: Rà quét thông tin thẻ tín dụng và dữ liệu nhạy cảm trên S3
**Câu hỏi**: Kiểm toán phát hiện nhiều nhân viên vô tình tải tài liệu chứa số thẻ tín dụng hoặc số định danh cá nhân (PII) lên các S3 bucket. Dịch vụ nào tự động phát hiện?  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **Amazon Macie**.

### Tình huống 6: Kiểm tra ai đã thực hiện thao tác xóa tài nguyên
**Câu hỏi**: Một database quan trọng bị xóa đột ngột. Cần xác định ai đã thực hiện lệnh xóa và từ IP nào.  
**✅ ĐÁP ÁN ĐÚNG**: Tra cứu nhật ký trong **AWS CloudTrail**.

### Tình huống 7: Đảm bảo toàn bộ S3 bucket trong công ty luôn được mã hóa
**Câu hỏi**: Cần một cơ chế tự động kiểm tra định kỳ và đánh dấu vi phạm nếu bất kỳ ai tạo mới S3 bucket mà không bật mã hóa.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **AWS Config** kết hợp rule kiểm tra tuân thủ `s3-bucket-server-side-encryption-enabled`.

---

## 🎓 Kiến Thức Bổ Sung Tốc Hành

### Cơ chế Mã hóa Phong bì của KMS (Envelope Encryption)
```
CÁCH THỨC HOẠT ĐỘNG:
1. Dùng Khóa Mã hóa Dữ liệu (DEK) để mã hóa dữ liệu gốc trực tiếp trên máy khách.
2. Dùng Khóa KMS (CMK) để mã hóa khóa DEK đó.
3. Lưu trữ gói dữ liệu đã mã hóa cùng với khóa DEK đã được mã hóa.

LỢI ÍCH CỐT LÕI:
├── Tốc độ mã hóa nhanh vượt trội (mã hóa dữ liệu lớn cục bộ).
├── Giảm thiểu lưu lượng mạng gửi tới KMS (KMS chỉ nhận lệnh mã hóa khóa DEK nhỏ).
└── Khóa KMS gốc (CMK) không bao giờ bị lộ hay rời khỏi hạ tầng bảo mật của KMS.
```

### 8 Tầng Bảo Vệ Chiều Sâu Cho Amazon S3 (Defense in Depth)
```
1. IAM Policies (Kiểm soát quyền người dùng theo nguyên tắc đặc quyền tối thiểu)
2. S3 Bucket Policies (Chính sách cấp quyền trên tài nguyên bucket)
3. S3 Block Public Access (Khóa toàn bộ truy cập công khai ở cấp account/bucket)
4. Mã hóa lưu trữ (SSE-S3, SSE-KMS, SSE-C)
5. S3 Versioning kết hợp MFA Delete (Chống ghi đè và xóa nhầm dữ liệu)
6. S3 Gateway VPC Endpoints (Đảm bảo truy cập chỉ đi qua mạng nội bộ riêng tư)
7. AWS CloudTrail S3 Data Events (Kiểm toán từng thao tác đọc/ghi file)
8. Amazon Macie (Tự động phát hiện dữ liệu nhạy cảm PII bị rò rỉ)
```

---

## 🚀 Ôn Tập Nhanh Trong 5 Phút (Quick Review)

### Cây Quyết Định Mã Hóa (Encryption Decision Tree)
```
1. Dữ liệu cần mã hóa ở trạng thái nào?
   - Dữ liệu lưu trữ (At Rest) → Chọn AWS KMS, S3 SSE.
   - Dữ liệu truyền tải (In Transit) → Chọn TLS/SSL, IPsec VPN.

2. Ai là người chịu trách nhiệm quản trị khóa?
   - AWS quản lý tự động, miễn phí → Chọn AWS Managed Keys.
   - Doanh nghiệp cần toàn quyền kiểm soát, phân quyền, xoay khóa → Chọn Customer Managed Keys (CMK).
   - Yêu cầu tuân thủ phần cứng phần cứng vật lý chuyên dụng riêng biệt → Chọn AWS CloudHSM.

3. Đối với Amazon S3, mức độ kiểm soát khóa như thế nào?
   - Đơn giản, mặc định của AWS → Chọn SSE-S3.
   - Cần kiểm toán lịch sử dùng khóa trên CloudTrail → Chọn SSE-KMS.
   - Doanh nghiệp tự giữ khóa riêng ngoài AWS → Chọn SSE-C.
   - Mã hóa trước khi tải lên S3 → Client-side Encryption.
```

---

## 🎯 Kiểm Tra Nhanh Trước Khi Làm Đề

1. Dịch vụ nào tự động xoay vòng mật khẩu Database? ➜ **AWS Secrets Manager**
2. Dịch vụ nào dùng ML phát hiện thông tin PII/thẻ tín dụng trên S3? ➜ **Amazon Macie**
3. Có thể bật mã hóa trực tiếp trên một RDS instance đang chạy không mã hóa không? ➜ **Không (Phải tạo snapshot rồi mã hóa bản copy)**
4. Dịch vụ nào ghi lại toàn bộ lịch sử các cuộc gọi API? ➜ **AWS CloudTrail**
5. Chi phí của AWS Shield Standard là bao nhiêu? ➜ **Hoàn toàn Miễn phí**
6. Giới hạn dung lượng mã hóa trực tiếp của AWS KMS là bao nhiêu? ➜ **4 KB** (lớn hơn phải dùng Envelope Encryption)
7. Dịch vụ nào phát hiện các mối đe dọa an ninh bằng Machine Learning? ➜ **Amazon GuardDuty**
8. Dịch vụ nào theo dõi và đánh giá sự tuân thủ cấu hình tài nguyên? ➜ **AWS Config**
