# 02: IAM - Tóm Tắt Siêu Tốc (Ultra Fast Learning) 🚀

## Khái niệm cơ bản về IAM (Identity and Access Management)
- **Dịch vụ miễn phí**, phạm vi Toàn cầu (Global service, không gắn liền với Region cụ thể).
- **Authentication (Xác thực - WHO)**: Bạn là ai? (Users, Roles).
- **Authorization (Phân quyền - WHAT)**: Bạn được phép làm gì? (Policies).
- **Mặc định**: Từ chối ngầm định (Implicit DENY) - Không được cấp phép rõ ràng thì mặc định không có quyền.

## Các thực thể trong IAM (Entities)

### Users (Người dùng)
- Định danh cố định dài hạn cho cá nhân hoặc ứng dụng.
- Tối đa **5.000 users** cho mỗi tài khoản AWS.
- Một user có thể thuộc tối đa **10 groups**.
- Hình thức truy cập: Mật khẩu web Console + Cặp Access Keys (Access Key ID & Secret Access Key) dùng cho CLI/SDK.
- **Tối đa 2 Access Keys** đang hoạt động cho mỗi User.

### Groups (Nhóm người dùng)
- Tập hợp các Users có chung vai trò công việc (Dev, Test, Admin, Billing...).
- **KHÔNG THỂ lồng nhóm (CANNOT nest groups)**: Nhóm không thể chứa nhóm khác.
- Gán chính sách (Policy) lên Group để tất cả User trong Group tự động kế thừa quyền.

### Roles (Vai trò)
- **Cung cấp thông tin xác thực tạm thời (Temporary credentials)** cho dịch vụ hoặc người dùng.
- **Không có thông tin đăng nhập dài hạn** (không có password, không có access keys lưu cứng).
- Sử dụng API **STS AssumeRole** để mượn quyền tạm thời.
- **Tình huống thi phổ biến**: Máy ảo EC2 cần truy cập S3 bucket, hoặc cấp quyền truy cập xuyên tài khoản (Cross-account access).

## Chính sách IAM (IAM Policies)

### Cấu trúc file JSON của Policy
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Sid": "AllowS3Access",
    "Effect": "Allow",
    "Action": ["s3:GetObject", "s3:ListBucket"],
    "Resource": [
      "arn:aws:s3:::my-bucket",
      "arn:aws:s3:::my-bucket/*"
    ],
    "Condition": {
      "IpAddress": {"aws:SourceIp": "203.0.113.0/24"}
    }
  }]
}
```

### 3 Loại Policy
1. **AWS Managed Policy**: Do chính AWS tạo và tự động cập nhật, dùng chung cho nhiều tài khoản, người dùng **không thể sửa**.
2. **Customer Managed Policy**: Do chính bạn tự viết và quản lý, toàn quyền chỉnh sửa và tái sử dụng cho nhiều User/Role.
3. **Inline Policy**: Viết gắn chết trực tiếp vào 1 User/Group/Role duy nhất (quan hệ 1:1), tự động bị xóa nếu thực thể đó bị xóa.

### Nguyên tắc đánh giá quyền (Policy Evaluation Logic)
- **Explicit DENY (Từ chối tường minh) LUÔN LUÔN THẮNG**: Bất kỳ Deny nào cũng sẽ chặn mọi Allow.
- **Thứ tự ưu tiên**: `Explicit Deny > Explicit Allow > Implicit Deny (Mặc định)`.

## Các nguyên tắc bảo mật tối ưu (Best Practices)
- ✅ Bật **MFA (Xác thực đa yếu tố)** cho tài khoản Root.
- ✅ **Khóa tài khoản Root**, không dùng Root cho công việc thường ngày.
- ✅ Tạo **IAM User riêng biệt** cho từng nhân sự (không dùng chung tài khoản).
- ✅ Dùng **Groups** để phân quyền, không gán quyền trực tiếp cho từng user đơn lẻ.
- ✅ Nguyên tắc **Đặc quyền tối thiểu (Least Privilege)**: Chỉ cấp đúng những quyền cần thiết để hoàn thành công việc.
- ✅ Thường xuyên **xoay vòng thông tin xác thực (Rotate credentials)**.
- ✅ Dùng **IAM Role** cho máy ảo EC2, tuyệt đối không lưu cứng Access Key vào file cấu hình máy ảo.
- ✅ Bật **AWS CloudTrail** để ghi nhật ký kiểm toán mọi hành động API trong tài khoản.

## Các phương thức MFA
- **Virtual MFA App**: Google Authenticator, Authy, Microsoft Authenticator trên smartphone (Phổ biến nhất).
- **Khóa bảo mật phần cứng U2F**: YubiKey cắm cổng USB.
- **Thiết bị Key Fob phần cứng chuyên dụng**: Gemalto token hiển thị mã 6 số.

## Liên kết định danh (Identity Federation)
- **SAML 2.0**: Đăng nhập bằng tài khoản doanh nghiệp (Active Directory, ADFS, Okta).
- **Web Identity Federation**: Đăng nhập bằng Google, Facebook, Amazon, Apple (OIDC).
- **Amazon Cognito**: Quản lý đăng nhập cho người dùng ứng dụng di động/web (hỗ trợ cả tài khoản nội bộ và mạng xã hội).
- **AWS IAM Identity Center (trước đây là AWS SSO)**: Đăng nhập 1 lần tập trung vào nhiều tài khoản AWS và ứng dụng đám mây.

## Hai công cụ kiểm toán bảo mật IAM quan trọng
- **IAM Credentials Report**:
  - Báo cáo cấp độ **Toàn bộ tài khoản (Account-level)**.
  - Liệt kê toàn bộ người dùng và trạng thái bảo mật của họ (đã bật MFA chưa, access key dùng lần cuối khi nào, password bao nhiêu ngày chưa đổi).
  - Sử dụng cho mục đích **Kiểm toán tuân thủ (Compliance Auditing)**.
- **IAM Access Advisor**:
  - Dữ liệu ở cấp độ **Từng cá nhân/Role (User/Role-level)**.
  - Cho biết user được cấp quyền vào những dịch vụ nào và **lần truy cập cuối cùng là khi nào**.
  - Dùng để thu hồi các quyền không còn sử dụng nhằm đạt chuẩn **Least Privilege**.

## Mẹo làm bài thi nhanh (Quick Exam Tips)
- Đề bài: "EC2 cần ghi file vào S3" ➜ **Luôn luôn chọn IAM Role gán vào EC2 Instance Profile** (loại ngay các đáp án lưu access key trên EC2).
- Đề bài: "Cấp quyền tạm thời cho ứng dụng bên ngoài hoặc tài khoản khác" ➜ **IAM Role kết hợp STS AssumeRole**.
- Đề bài: "Giới hạn quyền trần tối đa mà một admin ủy quyền có thể gán cho user khác" ➜ **Permission Boundary**.
- Đề bài: "Cần kiểm tra toàn bộ user nào chưa bật MFA để báo cáo kiểm toán" ➜ **IAM Credentials Report**.
- Đề bài: "Cần thu hồi các quyền S3/EC2 mà nhân viên không còn sử dụng trong 90 ngày qua" ➜ **IAM Access Advisor**.
