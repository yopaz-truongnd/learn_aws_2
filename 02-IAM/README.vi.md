# Module 02: Quản Lý Định Danh Và Truy Cập (IAM)

## 📚 Tổng Quan

AWS Identity and Access Management (IAM) là dịch vụ cốt lõi để kiểm soát an toàn việc truy cập tài nguyên AWS. Module này trình bày IAM user, group, role, policy và các best practice bảo mật cần cho kỳ thi SAA-C03.

**Tỷ trọng trong đề thi**: khoảng 15-20% (xuất hiện ở domain Security và xuyên suốt đề thi)

---

## 🎯 Mục Tiêu Học Tập

Sau module này, bạn có thể:

- ✅ Tạo và quản lý IAM user, group và role
- ✅ Viết và áp dụng IAM policy bằng JSON
- ✅ Triển khai xác thực đa yếu tố (MFA)
- ✅ Hiểu các best practice và nguyên tắc bảo mật của IAM
- ✅ Cấu hình truy cập chéo tài khoản (cross-account)
- ✅ Triển khai liên kết định danh (identity federation)
- ✅ Dùng IAM role cho EC2 instance và các dịch vụ

---

## 📖 Mục Lục

1. Tổng quan IAM
2. IAM User
3. IAM Group
4. IAM Role
5. IAM Policy
6. Xác thực đa yếu tố (MFA)
7. Best practice với IAM
8. Liên kết định danh
9. Mẹo thi
10. Câu hỏi luyện tập

---

## 1. Tổng Quan IAM

### 1.1 IAM là gì?

**AWS Identity and Access Management** cho phép bạn:
- Kiểm soát AI được truy cập tài nguyên AWS của bạn (Authentication - xác thực)
- Kiểm soát họ được làm GÌ (Authorization - phân quyền)
- Quản lý truy cập tập trung
- Không tính thêm phí (dịch vụ miễn phí)

### 1.2 Khái niệm chính

```
┌─────────────────────────────────────────┐
│           Thành phần của IAM            │
├─────────────────────────────────────────┤
│                                         │
│  Users    →  Từng người / ứng dụng      │
│  Groups   →  Tập hợp các user           │
│  Roles    →  Quyền cho dịch vụ          │
│  Policies →  Định nghĩa quyền           │
│                                         │
└─────────────────────────────────────────┘
```

### 1.3 Tính năng của IAM

- **Dịch vụ toàn cầu (global)**: không gắn với Region nào
- **Phân quyền chi tiết**: kiểm soát chính xác từng tài nguyên
- **Thông tin xác thực tạm thời**: cho role và federated user
- **Hỗ trợ MFA**: thêm một lớp bảo mật
- **Identity Federation**: tích hợp với thư mục người dùng của doanh nghiệp
- **Miễn phí**: không tốn thêm chi phí

**Mẹo thi**: 🎯 IAM là dịch vụ toàn cầu, thay đổi có hiệu lực ở mọi Region ngay.

---

## 2. IAM User

### 2.1 IAM User là gì?

IAM user đại diện cho một người hoặc một ứng dụng tương tác với AWS.

**Đặc điểm:**
- Thông tin xác thực dài hạn
- Có thể truy cập console (mật khẩu)
- Có thể truy cập bằng lập trình (access key)
- Tối đa 5.000 user cho mỗi tài khoản AWS

### 2.2 Tạo IAM User

**Hai kiểu truy cập:**

1. **Truy cập AWS Management Console**
   - Cần username và mật khẩu
   - Có thể bật MFA
   - Dành cho người dùng là con người

2. **Truy cập bằng lập trình (programmatic access)**
   - Access Key ID + Secret Access Key
   - Dùng cho CLI, SDK, gọi API
   - Dành cho ứng dụng và script

```bash
# Example: Using access keys with CLI
aws configure
AWS Access Key ID: AKIAIOSFODNN7EXAMPLE
AWS Secret Access Key: wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
Default region name: us-east-1
Default output format: json
```

### 2.3 Thông tin xác thực của user

**Password policy (chính sách mật khẩu):**
- Độ dài tối thiểu
- Yêu cầu các loại ký tự cụ thể
- Mật khẩu có hạn dùng
- Cấm dùng lại mật khẩu cũ
- Yêu cầu quản trị viên đặt lại

**Access key:**
- Mỗi user có tối đa 2 access key đang hoạt động
- Đổi định kỳ (best practice bảo mật)
- Không bao giờ nhúng vào code hay commit lên version control
- Ưu tiên dùng IAM role khi có thể

**Mẹo thi**: 🎯 KHÔNG BAO GIỜ chia sẻ access key. Dùng role cho EC2 thay vì nhúng key.

---

## 3. IAM Group

### 3.1 IAM Group là gì?

Một tập hợp IAM user dùng chung quyền.

**Điểm chính:**
- Đơn giản hoá việc quản lý quyền
- Một user có thể thuộc nhiều group
- Group không lồng nhau được (không có group trong group)
- Không có group mặc định

### 3.2 Mẫu chia group thường gặp

```
Cấu trúc tổ chức:
├── Administrators
│   ├── Toàn quyền AWS
│   └── Users: Alice, Bob
├── Developers
│   ├── Truy cập EC2, S3, RDS
│   └── Users: Charlie, Diana, Eve
├── Operators
│   ├── Chỉ đọc + CloudWatch
│   └── Users: Frank, Grace
└── Auditors
    ├── Chỉ đọc
    └── Users: Henry, Iris
```

### 3.3 Best Practice

- ✅ Gán quyền cho group, không gán cho từng user
- ✅ Đặt tên group rõ nghĩa (ví dụ "S3-Admins", "EC2-ReadOnly")
- ✅ Rà soát thành viên group định kỳ
- ❌ Đừng tạo riêng một group cho mỗi user

**Mẹo thi**: 🎯 Group dùng để tổ chức user, không dùng để chứa group khác.

---

## 4. IAM Role

### 4.1 IAM Role là gì?

Một tập quyền mà các thực thể được tin cậy (trusted entity) có thể "đảm nhận" (assume).

**Khác biệt chính so với user:**
- Không có thông tin xác thực dài hạn
- Dùng thông tin xác thực tạm thời
- User, ứng dụng hoặc dịch vụ đều có thể assume
- Trường hợp dùng: EC2 instance, Lambda function, truy cập chéo tài khoản

### 4.2 Thành phần của role

**Trust Policy** (Ai được assume role):
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": {
      "Service": "ec2.amazonaws.com"
    },
    "Action": "sts:AssumeRole"
  }]
}
```

**Permissions Policy** (Họ được làm gì):
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": ["s3:GetObject", "s3:PutObject"],
    "Resource": "arn:aws:s3:::my-bucket/*"
  }]
}
```

### 4.3 Trường hợp dùng role phổ biến

**1. EC2 Instance Role:**
```
EC2 Instance → Assume Role → Truy cập S3/DynamoDB/...
```
**Lợi ích**: code ứng dụng không cần chứa access key

**2. Truy cập chéo tài khoản:**
```
User ở Account A → Assume Role → Truy cập tài nguyên ở Account B
```

**3. Dịch vụ gọi dịch vụ:**
```
Lambda Function → Assume Role → Truy cập RDS/S3/...
```

**4. Federated user:**
```
Người dùng doanh nghiệp → SAML/OIDC → Assume Role → Truy cập AWS
```

### 4.4 EC2 Instance Role (Instance Profile)

```
Ứng dụng trên EC2:
  ↓
IAM Role gắn vào instance
  ↓
Thông tin xác thực tạm thời, tự động xoay vòng
  ↓
Truy cập dịch vụ AWS an toàn
```

**Best practice**: luôn dùng IAM role cho EC2 thay vì nhúng access key.

**Mẹo thi**: 🎯 Role cấp thông tin xác thực tạm thời. Rất phù hợp cho EC2 và Lambda.

---

## 5. IAM Policy

### 5.1 IAM Policy là gì?

Tài liệu JSON định nghĩa quyền.

**Các loại policy:**
1. **AWS Managed Policy**: do AWS tạo và duy trì
2. **Customer Managed Policy**: do bạn tạo và duy trì
3. **Inline Policy**: nhúng trực tiếp vào một user/group/role

### 5.2 Cấu trúc policy

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowS3ListBucket",
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::my-bucket",
      "Condition": {
        "StringLike": {
          "s3:prefix": ["home/${aws:username}/*"]
        }
      }
    }
  ]
}
```

**Các thành phần:**
- **Version**: phiên bản ngôn ngữ policy (luôn là "2012-10-17")
- **Statement**: một hoặc nhiều câu lệnh quyền
  - **Sid**: ID của statement (tuỳ chọn, cho dễ đọc)
  - **Effect**: "Allow" hoặc "Deny"
  - **Action**: hành động trên dịch vụ AWS (ví dụ "s3:GetObject")
  - **Resource**: ARN của tài nguyên bị tác động
  - **Condition**: điều kiện áp dụng policy (tuỳ chọn)

### 5.3 Ví dụ policy

**Chỉ đọc S3:**
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": [
      "s3:GetObject",
      "s3:ListBucket"
    ],
    "Resource": [
      "arn:aws:s3:::my-bucket",
      "arn:aws:s3:::my-bucket/*"
    ]
  }]
}
```

**Chỉ được Start/Stop EC2:**
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": [
      "ec2:StartInstances",
      "ec2:StopInstances"
    ],
    "Resource": "*",
    "Condition": {
      "StringEquals": {
        "ec2:ResourceTag/Environment": "Development"
      }
    }
  }]
}
```

### 5.4 Logic đánh giá quyền

```
Luồng quyết định:
1. Mặc định, mọi thứ bị DENY
2. Kiểm tra DENY tường minh → Nếu có, DENY (kết thúc)
3. Kiểm tra ALLOW tường minh → Nếu có, ALLOW
4. Nếu không có ALLOW tường minh → DENY (ngầm định)
```

**Quy tắc then chốt**: 🔴 **Explicit DENY luôn thắng!**

### 5.5 Policy Variable

Dùng biến để tạo quyền động:

```json
{
  "Effect": "Allow",
  "Action": "s3:*",
  "Resource": "arn:aws:s3:::my-bucket/home/${aws:username}/*"
}
```

**Biến thường dùng:**
- `${aws:username}` - tên IAM user
- `${aws:userid}` - ID duy nhất của IAM user
- `${aws:PrincipalAccount}` - ID tài khoản
- `${aws:CurrentTime}` - ngày giờ hiện tại

**Mẹo thi**: 🎯 Explicit DENY đè lên mọi câu lệnh ALLOW.

---

## 6. Xác Thực Đa Yếu Tố (MFA)

### 6.1 MFA là gì?

Lớp bảo mật bổ sung ngoài mật khẩu.

**Thứ bạn biết** (mật khẩu) + **thứ bạn có** (thiết bị MFA)

### 6.2 Các loại thiết bị MFA

**1. Virtual MFA Device (ứng dụng):**
- Google Authenticator
- Microsoft Authenticator
- Authy
- Phổ biến và tiện nhất

**2. Hardware MFA Device (thiết bị cứng):**
- Token Gemalto
- YubiKey
- Là thiết bị vật lý

**3. U2F Security Key:**
- YubiKey
- Một khoá dùng được cho nhiều root user và IAM user

### 6.3 Khi nào dùng MFA

**Bắt buộc với:**
- ✅ Tài khoản root (luôn luôn!)
- ✅ IAM user có quyền quản trị
- ✅ IAM user truy cập dữ liệu nhạy cảm

**Best practice:**
- Bật MFA cho mọi user truy cập console
- Dùng MFA cho các thao tác nhạy cảm qua lập trình

### 6.4 MFA với CLI

```bash
# Get temporary credentials with MFA
aws sts get-session-token \
  --serial-number arn:aws:iam::123456789012:mfa/username \
  --token-code 123456

# Returns temporary credentials valid for 12 hours
```

**Mẹo thi**: 🎯 Luôn bật MFA cho tài khoản root. Đây là best practice bảo mật rất quan trọng.

---

## 7. Best Practice Với IAM

### 7.1 Best practice bảo mật

1. **Cất kỹ thông tin đăng nhập root**
   - Bật MFA cho root
   - Không dùng root cho công việc hằng ngày
   - Xoá access key của root

2. **Cấp quyền tối thiểu (least privilege)**
   - Bắt đầu với quyền ít nhất
   - Thêm quyền khi cần
   - Rà soát và gỡ quyền không dùng

3. **Dùng group để gán quyền**
   - Không gắn policy trực tiếp vào user
   - Dễ quản lý khi quy mô lớn

4. **Dùng role cho ứng dụng**
   - Không nhúng access key vào code
   - Dùng IAM role cho EC2, Lambda...

5. **Đổi thông tin xác thực định kỳ**
   - Đổi mật khẩu theo chu kỳ
   - Xoay vòng access key mỗi 90 ngày
   - Gỡ thông tin xác thực không dùng

6. **Bật MFA**
   - Nhất là với user đặc quyền
   - Root và quản trị viên

7. **Dùng điều kiện trong policy**
   - Giới hạn theo địa chỉ IP
   - Yêu cầu MFA
   - Giới hạn theo thời gian

8. **Giám sát hoạt động**
   - Dùng CloudTrail để ghi log API
   - Xem báo cáo IAM credential report
   - Đặt cảnh báo cho hoạt động bất thường

### 7.2 Các AWS Managed Policy cần biết

| Tên policy | Mô tả |
|------------|-------|
| **AdministratorAccess** | Toàn quyền trên mọi dịch vụ AWS |
| **PowerUserAccess** | Quyền quản trị, trừ IAM |
| **ReadOnlyAccess** | Chỉ đọc trên mọi dịch vụ |
| **IAMFullAccess** | Toàn quyền, chỉ riêng IAM |
| **AmazonS3ReadOnlyAccess** | Chỉ đọc S3 |
| **AmazonEC2FullAccess** | Toàn quyền EC2 |

### 7.3 Nguyên tắc quyền tối thiểu

**Ví dụ xấu** ❌:
```json
{
  "Effect": "Allow",
  "Action": "*",
  "Resource": "*"
}
```

**Ví dụ tốt** ✅:
```json
{
  "Effect": "Allow",
  "Action": [
    "s3:GetObject",
    "s3:PutObject"
  ],
  "Resource": "arn:aws:s3:::my-specific-bucket/folder/*"
}
```

**Mẹo thi**: 🎯 Least privilege = chỉ đủ quyền để làm được việc.

---

## 8. Liên Kết Định Danh (Identity Federation)

### 8.1 Identity Federation là gì?

Cho phép người dùng truy cập AWS bằng thông tin đăng nhập từ nhà cung cấp định danh (identity provider) bên ngoài.

**Lợi ích:**
- Trải nghiệm đăng nhập một lần (SSO)
- Quản lý người dùng tập trung
- Không cần tạo IAM user cho từng người
- Tận dụng thư mục người dùng sẵn có của doanh nghiệp

### 8.2 Các phương thức federation

**1. SAML 2.0 Federation:**
- Active Directory của doanh nghiệp
- Microsoft ADFS
- Nhà cung cấp SAML 2.0 tự xây

```
User → Đăng nhập hệ thống công ty → SAML Assertion → AWS STS → Thông tin xác thực tạm thời
```

**2. Web Identity Federation:**
- Đăng nhập bằng Amazon
- Đăng nhập bằng Facebook
- Đăng nhập bằng Google
- Đăng nhập bằng Apple

**3. AWS SSO (nay là IAM Identity Center):**
- Quản lý truy cập tập trung
- Tích hợp với AWS Organizations
- Hỗ trợ ứng dụng SAML 2.0

**4. Custom Identity Broker:**
- Ứng dụng của bạn tự xác thực người dùng
- Gọi thẳng AWS STS
- Trả về thông tin xác thực tạm thời

### 8.3 AWS STS (Security Token Service)

**Cấp thông tin xác thực tạm thời, quyền hạn giới hạn:**

```bash
# Assume role
aws sts assume-role \
  --role-arn arn:aws:iam::123456789012:role/MyRole \
  --role-session-name my-session

# Returns:
# - AccessKeyId
# - SecretAccessKey
# - SessionToken
# - Expiration (default 1 hour, max 12 hours)
```

**Các API STS chính:**
- `AssumeRole` - assume một role
- `AssumeRoleWithSAML` - cho SAML federation
- `AssumeRoleWithWebIdentity` - cho web identity federation
- `GetSessionToken` - xác thực MFA
- `GetFederationToken` - cho identity broker

**Mẹo thi**: 🎯 Federation = danh tính bên ngoài truy cập AWS. Luôn dùng STS để cấp thông tin xác thực tạm thời.

---

## 🎯 Mẹo Thi

### Phải thuộc trước khi thi

1. **Cơ bản về IAM:**
   - User = thông tin xác thực dài hạn
   - Role = thông tin xác thực tạm thời
   - Group = tập hợp user (không lồng nhau)
   - Policy = định nghĩa quyền bằng JSON

2. **Đánh giá policy:**
   - Mặc định = Deny
   - Explicit Deny > Explicit Allow
   - Phải có Allow tường minh mới truy cập được

3. **Best practice:**
   - Không dùng root cho việc hằng ngày
   - Luôn bật MFA cho root
   - Dùng role cho EC2 (không dùng access key)
   - Cấp quyền tối thiểu
   - Đổi thông tin xác thực định kỳ

4. **Truy cập chéo tài khoản:**
   - Dùng IAM role
   - Định nghĩa trust relationship
   - Chuyển role trên console hoặc CLI

5. **Federation:**
   - SAML 2.0 cho thư mục doanh nghiệp
   - Web identity cho đăng nhập mạng xã hội
   - Luôn dùng AWS STS
   - Trả về thông tin xác thực tạm thời

### Tình huống thi thường gặp

**Tình huống 1**: *"An application running on EC2 needs to access S3. How should credentials be provided?"*
(Ứng dụng trên EC2 cần truy cập S3. Nên cấp thông tin xác thực thế nào?)
- **Đáp án**: gắn IAM role vào EC2 instance

**Tình huống 2**: *"A company wants employees to access AWS using their corporate credentials."*
(Công ty muốn nhân viên truy cập AWS bằng tài khoản công ty.)
- **Đáp án**: cấu hình SAML 2.0 federation với identity provider của công ty

**Tình huống 3**: *"A policy allows S3 access, but another policy explicitly denies it. What happens?"*
(Một policy cho phép truy cập S3 nhưng policy khác từ chối tường minh. Kết quả?)
- **Đáp án**: bị từ chối (explicit deny luôn thắng)

**Tình huống 4**: *"How to grant temporary access to an external auditor?"*
(Làm sao cấp quyền tạm thời cho kiểm toán viên bên ngoài?)
- **Đáp án**: tạo IAM role với quyền cần thiết, kiểm toán viên assume role đó

### Bảng từ khoá trong đề

| Từ khoá trong đề | Nghĩ ngay đến |
|------------------|---------------|
| "Temporary credentials" | IAM Role / STS |
| "Corporate directory" | SAML 2.0 Federation |
| "Social login" | Web Identity Federation |
| "EC2 needs access" | IAM Role (Instance Profile) |
| "Cross-account" | IAM Role kèm trust policy |
| "Least privilege" | Chỉ cấp quyền tối thiểu |
| "MFA" | Lớp bảo mật bổ sung |

---

## 📝 Câu Hỏi Luyện Tập

### Câu Hỏi 1
**Ứng dụng chạy trên EC2 instance cần truy cập object trong S3 bucket. Cách cấp quyền an toàn NHẤT là gì?**

A) Lưu thông tin xác thực AWS trong code ứng dụng  
B) Tạo IAM user và chia sẻ access key  
C) Gắn IAM role vào EC2 instance  
D) Cho S3 bucket truy cập công khai

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích**: Gắn IAM role vào EC2 là cách an toàn nhất. Role cấp thông tin xác thực tạm thời, tự xoay vòng, không phải lưu trong code.
</details>

### Câu Hỏi 2
**Một công ty muốn bắt buộc mọi lời gọi API tới S3 phải xác thực bằng MFA. Nên dùng tính năng IAM nào?**

A) IAM Group  
B) Điều kiện (Condition) trong IAM policy  
C) IAM Access Analyzer  
D) Service Control Policy

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích**: Điều kiện trong IAM policy có thể bắt buộc MFA. Ví dụ: `"aws:MultiFactorAuthPresent": "true"`
</details>

### Câu Hỏi 3
**Chuyện gì xảy ra khi một IAM policy từ chối tường minh một hành động, còn policy khác cho phép tường minh chính hành động đó?**

A) Hành động được phép  
B) Hành động bị từ chối  
C) Hai policy xung đột và báo lỗi  
D) Policy mới hơn được ưu tiên

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích**: Explicit deny luôn đè lên explicit allow. Đây là quy tắc nền tảng khi đánh giá IAM policy.
</details>

### Câu Hỏi 4
**Công ty cần cho nhân viên truy cập AWS bằng tài khoản Active Directory sẵn có. Nên triển khai gì?**

A) Tạo IAM user cho từng nhân viên  
B) Dùng Web Identity Federation  
C) Cấu hình SAML 2.0 federation  
D) Chia sẻ thông tin đăng nhập root

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích**: SAML 2.0 federation cho phép người dùng xác thực với Active Directory của công ty rồi truy cập AWS bằng thông tin xác thực tạm thời qua STS.
</details>

### Câu Hỏi 5
**Thực thể IAM nào dùng để định nghĩa quyền cho người dùng nhưng không gắn quyền trực tiếp được?**

A) IAM User  
B) IAM Group  
C) IAM Role  
D) IAM Policy

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích**: IAM group dùng để tổ chức user và gán quyền, nhưng thứ được gắn vào group là policy chứ không phải quyền trực tiếp. Ngoài ra, group không lồng nhau được.
</details>

### Câu Hỏi 6
**Solutions architect cần cho một công ty bên ngoài truy cập tạm một S3 bucket trong 7 ngày. Cách TỐT NHẤT là gì?**

A) Tạo IAM user kèm access key  
B) Cho S3 bucket công khai  
C) Tạo IAM role và chia sẻ thông tin để assume role  
D) Chia sẻ mật khẩu tài khoản AWS

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích**: Thực thể bên ngoài có thể assume IAM role nhờ trust policy để nhận thông tin xác thực tạm thời. Sau 7 ngày, bạn xoá role hoặc sửa trust policy.
</details>

---

## 🔗 Tài Liệu Bổ Sung

### Tài liệu chính thức của AWS
- [IAM User Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/)
- [IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [Policy Reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html)
- [STS API Reference](https://docs.aws.amazon.com/STS/latest/APIReference/)

### Bài thực hành
1. **Tạo IAM user và group**: dựng cấu trúc group cho tổ chức của bạn
2. **Viết IAM policy riêng**: tạo policy quyền tối thiểu cho từng trường hợp
3. **Gắn role vào EC2**: khởi chạy EC2 có IAM role và truy cập S3
4. **Bật MFA**: bật virtual MFA device cho IAM user của bạn
5. **Truy cập chéo tài khoản**: thiết lập assume role giữa hai tài khoản

### Bước tiếp theo
- ✅ Hoàn thành module này
- ➡️ **Tiếp theo**: [Module 03: Compute Services](../03-Compute/README.md)
- ⬅️ **Trước đó**: [Module 01: AWS Fundamentals](../01-AWS-Fundamentals/README.md)

---

**Tiến độ module**: 🎯 Đã nắm IAM  
**Thời gian học ước tính**: 6-8 giờ  
**Độ khó**: ⭐⭐ Trung cấp

---

[⬅️ Về README chính](../README.md) | [Module tiếp theo: Compute ➡️](../03-Compute/README.md)
