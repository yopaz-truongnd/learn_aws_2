# ⚡ Học Nhanh - IAM (Identity & Access Management)

> **Thời gian hoàn thành**: 45–60 phút | **Tỷ trọng đề thi**: ~15–20% (Kiến thức xuất hiện xuyên suốt mọi câu hỏi)

---

## 🎯 Các khái niệm bắt buộc phải nhớ (5 phút)

### Bộ tứ cốt lõi của IAM (UPGR)
```
USERS (Người dùng) → GROUPS (Nhóm) → POLICIES (Chính sách) → ROLES (Vai trò)
      Con người          Tập hợp              Quyền hạn             Dịch vụ
```

**Mẹo ghi nhớ: "U Go Play Rugby" = Users, Groups, Policies, Roles**

### 5 Quy tắc vàng bất biến
1. **Root user**: Bật MFA ngay lập tức, khóa lại và KHÔNG BAO GIỜ dùng cho các tác vụ hàng ngày.
2. **IAM users**: Dành cho từng con người cụ thể hoặc ứng dụng bên ngoài cần tương tác lâu dài.
3. **IAM roles**: Dành cho các dịch vụ AWS (như EC2, Lambda) và cấp quyền truy cập tạm thời.
4. **IAM policies**: Các tài liệu JSON định nghĩa quyền hạn (Cho phép hoặc Từ chối).
5. **IAM groups**: Gom nhóm người dùng theo phòng ban/vị trí để phân quyền đồng loạt, **không thể lồng nhóm**.

---

## 📊 Bảng tra cứu nhanh

### Bảng so sánh các thành phần IAM
| Thành phần | Đại diện cho | Thông tin đăng nhập | Mục đích tối ưu |
|---|---|---|---|
| **User** | Con người / Ứng dụng | Dài hạn (Password hoặc Access Key) | Truy cập cá nhân riêng biệt |
| **Group** | Tập hợp các Users | Không có thông tin đăng nhập | Quản lý quyền theo chức năng công việc |
| **Role** | Dịch vụ AWS / Ứng dụng ngoài | Tạm thời (STS credentials) | EC2, Lambda, truy cập xuyên tài khoản |
| **Policy** | Tài liệu quy tắc JSON | Không có | Định nghĩa hành động được phép/bị cấm |

### Phân loại Policy
| Loại | Phạm vi gán | Tình huống sử dụng |
|---|---|---|
| **AWS Managed** | Do AWS tạo & duy trì sẵn | Sử dụng cho các vai trò chuẩn phổ biến (như `ReadOnlyAccess`) |
| **Customer Managed** | Tự bạn tạo & tái sử dụng | Viết tùy chỉnh theo nhu cầu riêng của công ty, gán được cho nhiều thực thể |
| **Inline Policy** | Gán cứng vào 1 User/Group/Role | Ràng buộc 1:1 nghiêm ngặt, tự xóa khi thực thể bị xóa |
| **Identity-based** | Gán vào User, Group hoặc Role | Định nghĩa "Ai được phép làm gì" |
| **Resource-based** | Gán vào chính tài nguyên (S3 bucket, SQS) | Định nghĩa "Ai có quyền truy cập vào tài nguyên này" |

---

## 🔥 Các chủ đề trọng tâm trong đề thi

### 1. Cấu trúc tài liệu IAM Policy (Quy tắc VESPARC)
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "AllowS3SpecificBucket",
    "Effect": "Allow",
    "Principal": {"AWS": "arn:aws:iam::123456789012:root"},
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::my-bucket/*",
    "Condition": {
      "IpAddress": {"aws:SourceIp": "203.0.113.0/24"}
    }
  }]
}
```
* **V**ersion: Bắt buộc dùng `"2012-10-17"` (chuẩn hiện tại).
* **E**ffect: `"Allow"` hoặc `"Deny"`.
* **S**id: Định danh mô tả câu lệnh (tùy chọn).
* **P**rincipal: Ai được cấp quyền (chỉ xuất hiện trong Resource-based Policy).
* **A**ction: Các API thao tác (VD: `"ec2:StartInstances"`, `"s3:PutObject"`).
* **R**esource: Định danh tài nguyên ARN (VD: `"arn:aws:s3:::bucket-name/*"`).
* **C**ondition: Các điều kiện kích hoạt (VD: dải IP mạng văn phòng, bắt buộc bật MFA).

### 2. Nguyên tắc đánh giá: "Explicit Deny Luôn Thắng"
```
Quy trình ra quyết định của AWS:
1. Mặc định ban đầu = DENY (Từ chối ngầm định)
2. Quét toàn bộ policy: Có bất kỳ "Explicit DENY" nào không?
   └── NẾU CÓ ➜ DỪNG LẠI NGAY LẬP TỨC: TỪ CHỐI (DENY)
3. Có "Explicit ALLOW" nào không?
   └── NẾU CÓ ➜ CHO PHÉP (ALLOW)
4. Nếu không tìm thấy ALLOW nào ➜ TỪ CHỐI (DENY)
```

**Công thức ưu tiên**: `Explicit DENY > Explicit ALLOW > Implicit DENY (Mặc định)`

### 3. Truy cập xuyên tài khoản (Cross-Account Access)
```
Tài khoản A (Yêu cầu truy cập)            Tài khoản B (Chứa tài nguyên)
┌─────────────────────────┐               ┌─────────────────────────┐
│ IAM User / Application  │               │ S3 Bucket / DynamoDB    │
│            │            │               │            ▲            │
│            ▼            │               │            │            │
│   STS:AssumeRole        │──────────────►│    IAM Role B           │
│   (Nhận key tạm thời)   │               │ (Có Trust Policy cho A) │
└─────────────────────────┘               └─────────────────────────┘
```

**Quy trình 3 bước**:
1. Tại Tài khoản B: Tạo một **IAM Role** với quyền truy cập vào tài nguyên.
2. Thêm **Trust Policy** vào Role B cho phép Tài khoản A được phép Assume.
3. Tại Tài khoản A: User/App gọi lệnh `sts:AssumeRole` để lấy thông tin xác thực tạm thời và truy cập.

---

## 💡 Các tình huống đề thi thực tế (Exam Scenarios)

### Tình huống 1: Cấp quyền cho máy ảo EC2 ghi dữ liệu vào S3
- **Câu hỏi**: Ứng dụng chạy trên EC2 cần tải tệp tin lên S3 bucket.
- ❌ **SAI**: Tạo Access Key rồi lưu vào file code hoặc biến môi trường trên EC2.
- ✅ **ĐÚNG**: Tạo một **IAM Role** với quyền S3, gắn Role vào **Instance Profile** của EC2. Ứng dụng sẽ tự động lấy token tạm thời từ metadata service (IMDSv2).

### Tình huống 2: Cấp quyền cho đối tác / bên thứ ba kiểm toán
- **Câu hỏi**: Một công ty kiểm toán bên ngoài cần truy cập tạm thời vào tài nguyên của bạn.
- ✅ **ĐÚNG**: Cung cấp một **IAM Role** kèm Trust Policy và yêu cầu sử dụng **External ID** để phòng chống lỗ hổng bảo mật Confused Deputy.

### Tình huống 3: Giới hạn truy cập S3 chỉ từ mạng nội bộ công ty
- **Câu hỏi**: Đảm bảo nhân viên chỉ có thể tải tài liệu S3 khi đang ngồi tại dải IP văn phòng.
- ✅ **ĐÚNG**: Thêm khối `Condition` với khóa `aws:SourceIp` trong S3 Bucket Policy hoặc IAM Policy.

```json
"Condition": {
  "IpAddress": {
    "aws:SourceIp": "203.0.113.0/24"
  }
}
```

### Tình huống 4: Bắt buộc xác thực MFA khi thực hiện hành động nhạy cảm
- **Câu hỏi**: Bắt buộc người dùng phải xác thực 2 bước (MFA) thì mới được phép xóa file S3 (`s3:DeleteObject`).
- ✅ **ĐÚNG**: Sử dụng điều kiện `"Bool": {"aws:MultiFactorAuthPresent": "true"}`.

---

## 📝 Các con số giới hạn quan trọng cần nhớ (Limits)

- Tối đa **5.000 IAM Users** trên một tài khoản.
- Tối đa **300 Groups** trên một tài khoản.
- Một User có thể tham gia tối đa **10 Groups**.
- Tối đa **2 Access Keys** (kể cả Active/Inactive) cho một User.
- Tối đa **10 Managed Policies** được gán trực tiếp vào một User/Group/Role.

---

## 🎯 Bài tập phản xạ nhanh (Tự kiểm tra)

1. User có quyền ALLOW trong IAM Policy, nhưng tài nguyên S3 có Bucket Policy đặt DENY. Kết quả là gì? ➜ **Đáp án: DENY (Explicit Deny luôn thắng)**
2. Một IAM User mới tạo chưa được gán bất kỳ policy nào thì có quyền gì? ➜ **Đáp án: Không có quyền gì (Mặc định là Implicit Deny)**
3. Cách tốt nhất và bảo mật nhất để máy ảo EC2 gọi DynamoDB là gì? ➜ **Đáp án: Gán IAM Role cho EC2**
4. Các nhóm IAM Group có thể chứa một IAM Group khác bên trong không? ➜ **Đáp án: KHÔNG (Không thể lồng nhóm)**
5. IAM là dịch vụ phạm vi Regional (vùng) hay Global (toàn cầu)? ➜ **Đáp án: Global**
6. Số lượng Access Key tối đa cho một IAM User là bao nhiêu? ➜ **Đáp án: 2**
