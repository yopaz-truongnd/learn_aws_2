# IAM - Bộ Câu Hỏi Ôn Luyện (Practice Questions)

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi tự biên soạn** phục vụ mục đích học tập và ôn thi dựa trên tài liệu chính thức của AWS. Đây **KHÔNG PHẢI là đề thi lộ (exam dumps)** từ kỳ thi chứng chỉ chính thức của AWS.

## Bộ câu hỏi chuẩn format thi SAA-C03

---

### Câu hỏi 1
Một ứng dụng chạy trên các máy ảo Amazon EC2 cần đọc và ghi dữ liệu vào một Amazon S3 bucket. Đâu là giải pháp BẢO MẬT NHẤT (MOST secure) để cấp quyền truy cập này?

A. Tạo một IAM User với quyền truy cập theo chương trình (programmatic access) và lưu cặp Access Key vào máy ảo EC2  
B. Tạo một IAM Role có quyền truy cập S3 và gán (attach) Role đó vào máy ảo EC2 thông qua Instance Profile  
C. Cấu hình S3 bucket ở chế độ công khai (Public) và cho phép truy cập nặc danh  
D. Cấu hình thông tin đăng nhập của Root Account trên máy ảo EC2  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **IAM Roles** cung cấp thông tin xác thực bảo mật tạm thời (temporary credentials) và tự động xoay vòng định kỳ thông qua dịch vụ AWS STS.
- Bạn hoàn toàn không phải quản lý, lưu trữ hay nhúng các khóa dài hạn vào trong máy tính ảo.
- Đây là nguyên tắc bảo mật chuẩn mực hàng đầu của AWS (Best Practice).
- Phương án A sai: Lưu Access Key trên máy ảo tiềm ẩn nguy cơ bị lộ khi máy ảo bị tấn công hoặc khi lập trình viên vô tình commit file cấu hình lên git.
- Phương án C sai: Vi phạm nghiêm trọng nguyên tắc bảo mật thông tin.
- Phương án D sai: Tuyệt đối không bao giờ dùng Root Account cho ứng dụng.

**Tài liệu tham khảo:** IAM Roles, EC2 Instance Profiles, AWS Security Best Practices
</details>

---

### Câu hỏi 2
Một doanh nghiệp cần cấp quyền truy cập tạm thời cho một công ty kiểm toán độc lập bên ngoài để xem các file nhật ký CloudTrail lưu trong S3. Quyền truy cập này bắt buộc phải tự động hết hạn sau 7 ngày. Đâu là giải pháp TỐI ƯU NHẤT?

A. Tạo các IAM User cho kiểm toán viên và xóa thủ công các tài khoản này sau 7 ngày  
B. Tạo một IAM Role và cấp cho kiểm toán viên thông tin xác thực tạm thời thông qua dịch vụ AWS STS  
C. Chia sẻ mật khẩu và tài khoản Root trong vòng 7 ngày rồi đổi mật khẩu  
D. Tạo một đường link S3 Pre-signed URL có hiệu lực trong 7 ngày  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **AWS STS (Security Token Service)** chuyên cung cấp các thông tin xác thực tạm thời và tự động hết hạn sau khoảng thời gian phiên làm việc được chỉ định.
- Đối tác bên ngoài có thể thực hiện liên kết định danh (Federation) hoặc Assume Role an toàn mà không cần quản trị viên phải nhớ xóa tài khoản thủ công (giảm thiểu sai sót con người).
- Phương án A tốn công vận hành thủ công và dễ bị quên xóa.
- Phương án C là cấm kỵ trong bảo mật AWS.

**Tài liệu tham khảo:** AWS STS, Temporary Security Credentials, Cross-Account Access
</details>

---

### Câu hỏi 3
Một kiến trúc sư giải pháp đang viết một IAM Policy để cho phép một người dùng truy cập duy nhất vào một S3 bucket có tên là `"production-data"`, đồng thời không được phép truy cập vào bất kỳ bucket nào khác trong tài khoản. Cách tiếp cận nào là chính xác và đơn giản nhất?

A. Dùng hiệu ứng Allow cho bucket chỉ định  
B. Dùng hiệu ứng Deny cho tất cả các bucket ngoại trừ bucket đó  
C. Sử dụng hiệu ứng Allow rõ ràng cho bucket chỉ định, các bucket còn lại sẽ tự động bị từ chối ngầm định (Implicit Deny)  
D. Sử dụng Resource-based policy gắn trực tiếp lên S3 bucket  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- Theo cơ chế đánh giá quyền của IAM, mọi hành động không được cấp phép rõ ràng bằng câu lệnh **Allow** thì mặc định đều rơi vào trạng thái **Implicit Deny (Từ chối ngầm định)**.
- Do đó, bạn chỉ cần viết một câu lệnh `Allow` duy nhất trỏ vào `arn:aws:s3:::production-data` và `arn:aws:s3:::production-data/*`. Không cần thiết phải viết thêm các câu lệnh Deny phức tạp cho các bucket khác.

**Policy chuẩn:**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:*",
      "Resource": [
        "arn:aws:s3:::production-data",
        "arn:aws:s3:::production-data/*"
      ]
    }
  ]
}
```

**Tài liệu tham khảo:** IAM Policy Evaluation Logic, S3 IAM Policies
</details>

---

### Câu hỏi 4
Một công ty có quy định bảo mật rằng tất cả các IAM User bắt buộc phải xác thực đa yếu tố (MFA) thì mới được phép xóa bất kỳ đối tượng nào trong Amazon S3. Yêu cầu này có thể được thực thi bằng cách nào?

A. Bật tính năng MFA Delete trên S3 bucket  
B. Tạo một IAM Policy có khối `Condition` kiểm tra trạng thái MFA  
C. Sử dụng AWS Organizations Service Control Policies  
D. Cấu hình S3 bucket policy yêu cầu MFA  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Trong IAM Policy, bạn có thể áp dụng khóa điều kiện `"Bool": {"aws:MultiFactorAuthPresent": "true"}` đi kèm với hành động `"s3:DeleteObject"`. Nếu người dùng không đăng nhập bằng MFA, yêu cầu API xóa file sẽ tự động bị từ chối.
- Phương án A (MFA Delete trên bucket) chỉ áp dụng cho tài khoản Root khi xóa vĩnh viễn các version trong S3 Versioning, không phân quyền theo từng IAM User được.

**Ví dụ Policy:**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:DeleteObject",
      "Resource": "arn:aws:s3:::my-bucket/*",
      "Condition": {
        "Bool": {
          "aws:MultiFactorAuthPresent": "true"
        }
      }
    }
  ]
}
```

**Tài liệu tham khảo:** IAM Policy Conditions, MFA with IAM Policies
</details>

---

### Câu hỏi 5
Đội ngũ phát triển cần quyền chỉ đọc (read-only) đối với các máy ảo EC2 vào mọi thời điểm, nhưng quyền ghi (khởi động/dừng/sửa máy ảo) chỉ được phép thực hiện trong giờ hành chính (từ 9h sáng đến 5h chiều). Yêu cầu này có thể được triển khai như thế nào?

A. Sử dụng các điều kiện kiểm tra thời gian (time-based conditions) trong IAM Policy  
B. Gán và gỡ bỏ policy thủ công mỗi đầu giờ và cuối giờ hành chính  
C. Dùng AWS Lambda để tự động viết lại IAM Policy theo lịch giờ  
D. Tạo hai nhóm IAM Group riêng biệt và di chuyển người dùng qua lại giữa hai nhóm  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- IAM hỗ trợ sẵn các điều kiện dựa trên thời gian thực tế bằng khóa `aws:CurrentTime` kết hợp với toán tử `DateGreaterThan` và `DateLessThan`.
- Điều này cho phép chính sách tự động cấp phép các thao tác nhạy cảm trong khung giờ quy định mà không cần can thiệp thủ công hay viết code tự động phức tạp.

**Tài liệu tham khảo:** IAM Policy Conditions, Time-Based Access Control
</details>

---

### Câu hỏi 6
Một công ty muốn cho phép nhân viên tự đổi mật khẩu tài khoản IAM của chính họ trên AWS Console nhưng không được cấp bất kỳ quyền hạn nào khác. AWS Managed Policy nào nên được gán cho nhân viên?

A. `IAMFullAccess`  
B. `IAMUserChangePassword`  
C. `IAMReadOnlyAccess`  
D. `PowerUserAccess`  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **`IAMUserChangePassword`** là policy có sẵn do AWS duy trì, được thiết kế chuyên biệt để phục vụ tính năng tự quản lý mật khẩu của người dùng (Self-service password change) theo đúng nguyên tắc đặc quyền tối thiểu (Least Privilege).
- Các phương án khác đều cấp thừa quyền hoặc thiếu quyền ghi mật khẩu mới.

**Tài liệu tham khảo:** AWS Managed Policies, Self-Service Password Management
</details>

---

### Câu hỏi 7
Một tập đoàn sở hữu hàng chục tài khoản AWS khác nhau. Họ muốn quản lý tập trung ranh giới quyền hạn tối đa trên toàn bộ các tài khoản này từ một nơi duy nhất. Đâu là giải pháp TỐI ƯU NHẤT?

A. Tạo các IAM Policy giống hệt nhau thủ công trong từng tài khoản đơn lẻ  
B. Sử dụng AWS Organizations kết hợp Service Control Policies (SCPs)  
C. Sử dụng IAM Roles trong từng tài khoản  
D. Dùng chung một IAM User cho nhiều tài khoản  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **Service Control Policies (SCPs)** trong AWS Organizations là công cụ duy nhất cho phép quản trị viên tập đoàn thiết lập ranh giới trần quyền hạn tối đa (guardrails) áp dụng tập trung từ tài khoản gốc xuống tất cả các tài khoản thành viên.
- IAM Users không thể chia sẻ dùng chung giữa các tài khoản AWS khác nhau.

**Tài liệu tham khảo:** AWS Organizations, Service Control Policies
</details>

---

### Câu hỏi 8
Một doanh nghiệp sử dụng giao thức SAML 2.0 để cho phép nhân viên đăng nhập vào AWS bằng tài khoản Microsoft Active Directory của công ty. Loại hình truy cập này được gọi là gì?

A. IAM User access  
B. Root account access  
C. Liên kết định danh (Federated access)  
D. Programmatic access  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **Federated Access (Liên kết định danh)** là cơ chế cho phép người dùng sử dụng danh tính có sẵn tại hệ thống máy chủ nội bộ doanh nghiệp (Identity Provider - IdP như Active Directory, Okta, Ping Identity) thông qua chuẩn SAML 2.0 để mượn quyền tạm thời vào AWS mà không cần tạo riêng lẻ từng tài khoản IAM User trên đám mây.

**Tài liệu tham khảo:** Identity Federation, SAML 2.0, AWS STS
</details>

---

### Câu hỏi 9
Phát biểu nào sau đây về các loại chính sách IAM là CHÍNH XÁC?

A. Identity-based policy được gắn trực tiếp lên các tài nguyên (resources)  
B. Resource-based policy được gắn vào các danh tính người dùng (users, roles)  
C. Identity-based policy định nghĩa quyền hạn cho Users, Groups và Roles  
D. Resource-based policy không thể cấp quyền cho các tài khoản AWS khác  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **Identity-based policy (Chính sách dựa trên danh tính)**: Được gán vào User, Group, Role để trả lời câu hỏi: "Đối tượng này được phép làm những gì?".
- **Resource-based policy (Chính sách dựa trên tài nguyên)**: Được gắn trực tiếp vào tài nguyên (như S3 Bucket Policy, SQS Queue Policy, KMS Key Policy) và hoàn toàn CÓ THỂ cấp quyền cho các tài khoản AWS bên ngoài (Cross-account).

**Tài liệu tham khảo:** IAM Policy Types, Identity vs Resource-based Policies
</details>

---

### Câu hỏi 10
Một hàm AWS Lambda cần đọc và ghi dữ liệu vào các bảng Amazon DynamoDB. Đâu là cách chuẩn xác nhất để cấp quyền cho hàm Lambda này?

A. Tạo một IAM User với cặp Access Key cho hàm Lambda  
B. Tạo một IAM Execution Role cho hàm Lambda và cấp quyền thao tác với DynamoDB  
C. Cấu hình phân quyền trực tiếp trong file code của hàm Lambda  
D. Sử dụng Resource-based policy trên bảng DynamoDB  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Mọi tài nguyên Serverless/Compute như AWS Lambda đều sử dụng **Execution Role** (Vai trò thực thi). Khi hàm Lambda chạy, dịch vụ AWS Lambda sẽ tự động Assume Role này để nhận token xác thực tạm thời tương tác với DynamoDB.
- DynamoDB không hỗ trợ Resource-based policy như S3.

**Tài liệu tham khảo:** Lambda Execution Roles, Service Roles
</details>

---

### Câu hỏi 11
Đoạn điều kiện sau trong một IAM Policy có tác dụng gì?

```json
"Condition": {
  "IpAddress": {
    "aws:SourceIp": "203.0.113.0/24"
  }
}
```

A. Chỉ cho phép truy cập nếu yêu cầu gửi đến xuất phát từ dải IP được chỉ định (khi dùng với Effect Allow)  
B. Từ chối truy cập từ dải IP được chỉ định  
C. Tự động ghi nhật ký các truy cập từ dải IP này  
D. Điều hướng lưu lượng mạng qua dải IP được chỉ định  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- Khóa điều kiện `aws:SourceIp` kiểm tra địa chỉ IP nguồn công khai của gói tin yêu cầu API gửi tới AWS. Khi kết hợp với `"Effect": "Allow"`, nó đảm bảo chính sách chỉ có hiệu lực cho các yêu cầu xuất phát từ dải IP nội bộ được khai báo.

**Tài liệu tham khảo:** IAM Policy Conditions, IP-based Access Control
</details>

---

### Câu hỏi 12
Một công ty muốn đảm bảo các lập trình viên khi sử dụng IAM không thể tự ý khởi chạy các máy ảo EC2 có kích thước lớn hơn loại `t3.medium`. Yêu cầu này được thực thi bằng cách nào?

A. Sử dụng IAM Policy với khóa điều kiện kiểm tra loại instance (`ec2:InstanceType`)  
B. Sử dụng các quy tắc AWS Config  
C. Sử dụng AWS Budgets  
D. Sử dụng hạn ngạch dịch vụ EC2 service limits  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- IAM Policy hỗ trợ khóa điều kiện `"StringEquals": {"ec2:InstanceType": ["t3.micro", "t3.small", "t3.medium"]}` kết hợp với hành động `ec2:RunInstances`. Nếu người dùng chọn loại máy ảo lớn hơn (như m5.large, c5.xlarge), hành động khởi chạy sẽ bị từ chối ngay lập tức.
- AWS Config chỉ phát hiện sau khi máy ảo đã chạy chứ không ngăn chặn được hành động tạo.

**Tài liệu tham khảo:** IAM Policy Conditions, EC2 Instance Type Restrictions
</details>

---

### Câu hỏi 13
Số lượng nhóm (IAM Groups) tối đa mà một IAM User có thể tham gia là bao nhiêu?

A. 5 nhóm  
B. 10 nhóm  
C. 20 nhóm  
D. Không giới hạn  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Theo quy định hạn ngạch mặc định của AWS IAM, một người dùng (IAM User) có thể thuộc tối đa **10 Groups**.
- Các con số hạn ngạch khác cần nhớ: Tối đa 5.000 Users/tài khoản, 300 Groups/tài khoản, tối đa 2 Access Keys/user.

**Tài liệu tham khảo:** IAM Quotas and Limits
</details>

---

### Câu hỏi 14
Một lập trình viên vô tình tải (commit) file cấu hình chứa cặp AWS Access Key lên một kho lưu trữ mã nguồn công khai (GitHub public repo). Quản trị viên cần thực hiện hành động nào NGAY LẬP TỨC (IMMEDIATELY)?

A. Đổi mật khẩu của IAM User đó  
B. Xóa repository trên GitHub  
C. Vô hiệu hóa (Deactivate) và xóa bỏ (Delete) cặp Access Key bị lộ  
D. Bật tính năng xác thực MFA trên tài khoản  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- Ngay khi phát hiện lộ thông tin xác thực, hành động khẩn cấp số 1 là **vô hiệu hóa và xóa ngay cặp Access Key** đó trên AWS Console để vô hiệu hóa quyền truy cập của kẻ tấn công. Sau đó kiểm tra CloudTrail để rà soát các tài nguyên độc hại có thể đã bị tạo.
- Xóa repo trên GitHub không có tác dụng vì các bot quét tự động trên internet có thể đã sao chép key chỉ trong vài giây sau khi commit.

**Tài liệu tham khảo:** AWS Security Best Practices, Incident Response
</details>

---

### Câu hỏi 15
Thực thể IAM nào sau đây có thể sở hữu đồng thời cả Trust Policy (Chính sách tin cậy) và Permissions Policy (Chính sách quyền hạn)?

A. IAM User  
B. IAM Group  
C. IAM Role  
D. IAM Policy  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **IAM Role** là thực thể duy nhất sở hữu 2 loại policy:
  1. **Trust Policy (Chính sách tin cậy)**: Quy định AI (Principal nào) được phép mượn (Assume) vai trò này.
  2. **Permissions Policy (Chính sách quyền hạn)**: Quy định khi đã mượn được vai trò này rồi thì ĐƯỢC PHÉP LÀM GÌ trên các tài nguyên AWS.

**Tài liệu tham khảo:** IAM Roles, Trust Policies, Role Assumption
</details>

---

### Câu hỏi 16
Một công ty cần cho phép ứng dụng của nhà cung cấp bên thứ ba truy cập vào S3 bucket của mình mà không muốn tạo tài khoản IAM User cho họ. Đâu là giải pháp TỐI ƯU NHẤT?

A. Chia sẻ thông tin tài khoản Root  
B. Tạo Cross-account IAM Role kết hợp sử dụng External ID  
C. Chuyển đổi S3 bucket sang chế độ công khai  
D. Sử dụng S3 Pre-signed URLs  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **Cross-account IAM Role** cho phép tài khoản AWS của đối tác mượn quyền truy cập tài nguyên của bạn.
- Bắt buộc phải sử dụng thêm điều kiện **External ID** (`sts:ExternalId`) trong Trust Policy để ngăn chặn lỗ hổng bảo mật kinh điển **Confused Deputy Problem** (khi đối tác phục vụ nhiều khách hàng khác nhau).

**Tài liệu tham khảo:** Cross-Account Access, External ID, Confused Deputy Problem
</details>

---

### Câu hỏi 17
Kết quả mặc định khi không có bất kỳ IAM Policy nào đề cập rõ ràng (Allow hoặc Deny) đến một hành động API cụ thể là gì?

A. Cho phép (Allow)  
B. Từ chối (Deny)  
C. Hiển thị hộp thoại hỏi phê duyệt  
D. Chỉ ghi nhật ký hành động mà không chặn  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- IAM hoạt động theo nguyên tắc an toàn mặc định: **Implicit Deny (Từ chối ngầm định)**. Nếu một hành động không được cấp phép bằng câu lệnh `Allow` rõ ràng trong bất kỳ policy nào có hiệu lực, yêu cầu đó sẽ tự động bị từ chối.

**Tài liệu tham khảo:** IAM Policy Evaluation Logic
</details>

---

### Câu hỏi 18
Một công ty muốn cung cấp cho khách hàng vãng lai (chưa đăng nhập tài khoản) quyền tải xuống một file PDF từ S3 bucket trong thời gian tối đa 1 giờ. Dịch vụ/cơ chế nào nên được áp dụng?

A. Cấp thông tin tài khoản IAM User tạm thời  
B. Sử dụng S3 Pre-signed URLs với thời gian hết hạn 3600 giây  
C. Sử dụng S3 Bucket Policy  
D. Cấp một IAM Role  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **S3 Pre-signed URL** cho phép chủ sở hữu bucket tạo ra một đường link tải file độc nhất có nhúng kèm chữ ký bảo mật tạm thời. Người nhận link có thể tải file trực tiếp qua trình duyệt mà không cần tài khoản AWS, và link sẽ tự động hết hạn sau thời gian quy định (ví dụ 1 giờ = 3600 giây).

**Tài liệu tham khảo:** S3 Pre-signed URLs, Temporary Access
</details>

---

### Câu hỏi 19
Mục đích cốt lõi của tính năng Ranh giới quyền hạn IAM (Permissions Boundaries) là gì?

A. Đặt ra trần quyền hạn tối đa mà một thực thể IAM có thể được cấp  
B. Cấp thêm các quyền hạn mới vượt ngoài các policy hiện có  
C. Thay thế hoàn toàn cho các IAM Policy thông thường  
D. Mã hóa thông tin đăng nhập IAM  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **Permissions Boundary** là một tính năng nâng cao dùng để ủy quyền quản trị an toàn (Delegated Administration). Nó đặt ra một **mức trần quyền hạn tối đa**. Dù sau đó lập trình viên có tự gán cho mình quyền `AdministratorAccess` thì các hành động vượt quá Permissions Boundary vẫn sẽ bị chặn lại, ngăn chặn nguy cơ leo thang đặc quyền (Privilege Escalation).

**Tài liệu tham khảo:** IAM Permissions Boundaries, Delegated Administration
</details>

---

### Câu hỏi 20
Theo các khuyến nghị bảo mật tốt nhất của AWS, hành động nào sau đây bắt buộc phải kích hoạt xác thực đa yếu tố (MFA) đối với tài khoản Root? (Chọn HAI đáp án)

A. Đăng nhập vào AWS Management Console bằng tài khoản Root  
B. Thay đổi các cài đặt gốc của tài khoản (Account settings, đổi gói Support, đóng tài khoản)  
C. Khởi chạy máy ảo EC2 thông thường  
D. Xóa các đối tượng trong S3 bucket thông thường  
E. Xem bảng kê chi phí hàng tháng  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A, B**

**Giải thích:**
- Tài khoản Root sở hữu toàn quyền tuyệt đối không thể bị giới hạn trên tài nguyên AWS. Do đó, Best Practice số 1 là **bắt buộc phải kích hoạt MFA ngay lập tức khi đăng nhập Console bằng Root**, và các tác vụ thay đổi cài đặt cốt lõi tài khoản (như đổi email, đổi gói Support, đóng tài khoản) luôn đòi hỏi xác thực bảo vệ cấp cao này.

**Tài liệu tham khảo:** Root Account Best Practices, MFA, AWS Account Security
</details>

---

## Tổng kết kiến thức Module 02 - IAM

- **Tổng số câu hỏi**: 20 câu hỏi trắc nghiệm trọng điểm.
- **Các từ khóa "vàng" cần nhớ khi đi thi**:
  1. EC2 cần truy cập AWS services ➔ **IAM Role + Instance Profile**.
  2. Quyền truy cập tạm thời ➔ **AWS STS (AssumeRole)**.
  3. Thứ tự đánh giá quyền ➔ **Explicit Deny > Explicit Allow > Implicit Deny**.
  4. Quản trị phân quyền đa tài khoản ➔ **AWS Organizations + SCPs**.
  5. Đối tác bên thứ ba cần truy cập ➔ **Cross-account Role + External ID**.
  6. Khách vãng lai tải file có thời hạn ➔ **S3 Pre-signed URL**.
  7. Ủy quyền tạo role an toàn, chống leo thang đặc quyền ➔ **Permissions Boundary**.
  8. Kiểm tra tình trạng bảo mật tài khoản (MFA, pass) ➔ **IAM Credentials Report**.
  9. Kiểm tra dịch vụ không sử dụng để áp dụng Least Privilege ➔ **IAM Access Advisor**.
