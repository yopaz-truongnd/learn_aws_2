# Dịch vụ Giám Sát và Quản Trị (Monitoring) - Câu hỏi luyện tập (Practice Questions)

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi luyện tập nguyên bản** được biên soạn cho mục đích học tập dựa trên tài liệu chính thức của AWS. Đây **KHÔNG PHẢI là đề thi thật** trích xuất từ kỳ thi chứng chỉ AWS.

## Câu hỏi Chuẩn Đề thi (SAA-C03)

---

### Câu hỏi 1
Một công ty muốn theo dõi mức độ sử dụng bộ nhớ RAM (Memory Utilization) của các máy ảo EC2 và kích hoạt cảnh báo khi dung lượng RAM sử dụng vượt quá 80%. Giải pháp nào sau đây là CHÍNH XÁC NHẤT?

A. Bật tính năng Detailed Monitoring trên EC2 instances và tạo CloudWatch alarm dựa trên chỉ số memory metric mặc định  
B. Cài đặt CloudWatch Unified Agent lên các EC2 instances, cấu hình agent gửi chỉ số memory metrics lên CloudWatch, sau đó tạo CloudWatch alarm  
C. Sử dụng AWS Systems Manager Session Manager để xem chỉ số memory metrics và tạo cảnh báo thủ công  
D. Bật ghi nhật ký CloudTrail và dùng CloudWatch Logs Insights để truy vấn mức sử dụng RAM  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Các EC2 instance **KHÔNG gửi chỉ số bộ nhớ RAM (Memory) lên CloudWatch theo mặc định** (CloudWatch chỉ tự động theo dõi CPU, Disk I/O, Network I/O và Status Checks ở tầng ảo hóa hypervisor).
- Bắt buộc phải cài đặt **CloudWatch Unified Agent** (hoặc Custom Script) bên trong hệ điều hành máy khách để thu thập và đẩy Memory Metrics lên CloudWatch dưới dạng Custom Metrics.
- Sau khi CloudWatch nhận được chỉ số này, ta mới có thể tạo CloudWatch Alarm để kích hoạt cảnh báo tự động khi vượt quá 80%.

**Tài liệu tham khảo:** CloudWatch Agent, EC2 Monitoring, Custom Metrics
</details>

---

### Câu hỏi 2
Đội ngũ an ninh cần xác định xem tài khoản IAM User nào đã thực hiện lệnh xóa (Terminate) một máy ảo EC2 quan trọng vào tuần trước. Họ nên sử dụng dịch vụ AWS nào?

A. Amazon CloudWatch Logs  
B. AWS Config  
C. AWS CloudTrail  
D. AWS Systems Manager  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **AWS CloudTrail** ghi nhận toàn bộ các cuộc gọi API diễn ra trong tài khoản AWS, bao gồm thông tin chi tiết: **AI (User Identity nào)** đã thực hiện, **HÀNH ĐỘNG GÌ (API `TerminateInstances`)**, **VÀO THỜI ĐIỂM NÀO (Timestamp)**, và **TỪ ĐÂU (Địa chỉ IP nguồn)**.
- CloudWatch Logs dùng để lưu trữ nhật ký ứng dụng chứ không kiểm toán các cuộc gọi API AWS.
- AWS Config theo dõi sự thay đổi cấu hình tài nguyên nhưng không nhằm mục đích chỉ đích danh người gọi API kiểm toán.

**Tài liệu tham khảo:** CloudTrail, API Call Auditing, Governance
</details>

---

### Câu hỏi 3
Một công ty cần đảm bảo rằng tất cả các Amazon S3 buckets đều phải được bật tính năng Versioning và tự động nhận cảnh báo ngay khi có bucket vi phạm quy định này. Dịch vụ nào nên được sử dụng?

A. AWS CloudTrail kết hợp CloudWatch Logs  
B. Amazon CloudWatch với custom metrics  
C. AWS Config kết hợp với AWS Managed Rules  
D. AWS Systems Manager State Manager  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **AWS Config** là dịch vụ chuyên trách đánh giá tính tuân thủ cấu hình của tài nguyên so với các quy tắc mong muốn.
- Cung cấp sẵn Managed Rule `s3-bucket-versioning-enabled` để liên tục quét và phát hiện các S3 bucket chưa bật Versioning.
- Khi phát hiện tài nguyên vi phạm (Non-compliant), AWS Config có thể tự động gửi thông báo qua Amazon SNS hoặc EventBridge.

**Tài liệu tham khảo:** AWS Config, Config Rules, Compliance Auditing
</details>

---

### Câu hỏi 4
Một Solutions Architect cần truy cập dòng lệnh vào các EC2 instance trong Private Subnet để xử lý sự cố mà không muốn mở cổng SSH (port 22) và không muốn phải quản trị các cặp khóa SSH Key Pairs. Dịch vụ AWS nào cung cấp khả năng này?

A. AWS CloudShell  
B. AWS Systems Manager Session Manager  
C. Amazon EC2 Instance Connect  
D. AWS Direct Connect  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Systems Manager Session Manager** cung cấp quyền truy cập Shell bảo mật trực tiếp thông qua trình duyệt hoặc AWS CLI mà:
  - **Không cần mở bất kỳ cổng Inbound nào (không cần mở port 22)**.
  - **Không cần quản lý hay phân phối các file SSH Private Key**.
  - Không cần máy chủ Bastion Host hay Public IP (giao tiếp qua SSM Agent và outbound HTTPS port 443 hoặc VPC Endpoints).
  - Toàn bộ phiên làm việc đều được xác thực qua IAM và ghi vết kiểm toán trong CloudTrail.

**Tài liệu tham khảo:** Systems Manager Session Manager, Secure Access
</details>

---

### Câu hỏi 5
Một công ty muốn tự động hóa việc cập nhật các bản vá lỗi hệ điều hành (OS Patching) cho toàn bộ đội máy ảo EC2 của họ trong khung giờ bảo trì định kỳ đã lên lịch trước. Họ nên sử dụng dịch vụ AWS nào?

A. AWS CloudFormation với custom scripts  
B. AWS Systems Manager Patch Manager  
C. Amazon EventBridge kết hợp Lambda  
D. AWS Config với remediation actions  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Systems Manager Patch Manager** tự động hóa quy trình quét và cài đặt các bản vá lỗi bảo mật cũng như cập nhật hệ điều hành cho cả EC2 và máy chủ on-premises.
- Kết hợp với **Patch Baselines** (xác định loại bản vá nào được chấp thuận) và **Maintenance Windows** (khung giờ bảo trì theo lịch trình) để triển khai an toàn mà không ảnh hưởng tới giờ cao điểm của người dùng.

**Tài liệu tham khảo:** Systems Manager Patch Manager, Maintenance Windows
</details>

---

### Câu hỏi 6
Một ứng dụng ghi dữ liệu nhật ký vào CloudWatch Logs. Đội vận hành muốn nhận được thông báo cảnh báo tức thì ngay khi từ khóa `"ERROR"` xuất hiện nhiều hơn 10 lần trong khoảng thời gian 5 phút. Cần cấu hình hệ thống như thế nào?

A. Dùng CloudWatch Logs Insights để truy vấn định kỳ và kiểm tra thủ công  
B. Tạo một Metric Filter để đếm số lần xuất hiện của từ khóa "ERROR", sau đó tạo CloudWatch Alarm dựa trên chỉ số vừa tạo  
C. Xuất log sang Amazon S3 và dùng Amazon Athena để truy vấn  
D. Dùng CloudTrail để theo dõi các sự kiện lỗi và tạo thông báo SNS  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Metric Filters** trong CloudWatch Logs cho phép quét và trích xuất các mẫu ký tự (pattern như `"ERROR"`) từ nội dung dòng log văn bản thô để chuyển đổi thành một chỉ số số học (Custom Metric).
- Sau đó, tạo một **CloudWatch Alarm** trên chỉ số này với điều kiện `> 10` trong khoảng thời gian `Period = 5 phút` và gán Action gửi thông báo qua **Amazon SNS Topic**.

**Tài liệu tham khảo:** CloudWatch Logs, Metric Filters, CloudWatch Alarms
</details>

---

### Câu hỏi 7
Một doanh nghiệp cần theo dõi toàn bộ lịch sử các thay đổi cấu hình đối với các Security Groups xuyên suốt nhiều tài khoản AWS và nhiều Region khác nhau trên một bảng điều khiển tập trung duy nhất. Đâu là giải pháp HIỆU QUẢ NHẤT?

A. Bật CloudTrail độc lập ở từng tài khoản và từng region  
B. Viết các hàm Lambda để giám sát sự thay đổi của security group  
C. Sử dụng AWS Config kết hợp với một Config Aggregator  
D. Dùng CloudWatch Events ở từng region  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **AWS Config** theo dõi và ghi nhận dòng thời gian các thay đổi cấu hình tài nguyên.
- **Config Aggregator** là tính năng cao cấp cho phép tổng hợp dữ liệu cấu hình và mức độ tuân thủ từ nhiều tài khoản AWS (thông qua AWS Organizations) và từ nhiều Region về một tài khoản quản trị tập trung.

**Tài liệu tham khảo:** AWS Config, Config Aggregator, Multi-Account Management
</details>

---

### Câu hỏi 8
Một Solutions Architect cần chạy một script cài đặt bản vá bảo mật khẩn cấp đồng loạt trên toàn bộ hàng trăm máy ảo EC2 mà không cần đăng nhập SSH vào từng máy. Dịch vụ nào cung cấp khả năng này?

A. AWS Systems Manager Run Command  
B. AWS Lambda kết hợp EC2 API  
C. Amazon CloudWatch Events  
D. AWS Config Remediation  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Systems Manager Run Command** cho phép quản trị viên thực thi các lệnh shell (Bash, PowerShell) hoặc script từ xa đồng loạt trên quy mô lớn tới hàng loạt máy chủ mà **không cần mở cổng SSH hay quản lý SSH keys**.
- Cung cấp cơ chế kiểm soát tốc độ thực thi (Rate Control), ngưỡng chịu lỗi (Error Threshold) và toàn bộ lịch sử thực thi được ghi nhận trong CloudTrail.

**Tài liệu tham khảo:** Systems Manager Run Command, Fleet Management
</details>

---

### Câu hỏi 9
Một tổ chức muốn tự động phát hiện các hành vi gọi API bất thường bằng Machine Learning, ví dụ như sự bùng nổ đột biến số lượng máy ảo EC2 được tạo ra trong một khoảng thời gian ngắn. Tính năng nào của CloudTrail nên được kích hoạt?

A. CloudTrail Data Events  
B. CloudTrail Management Events  
C. CloudTrail Insights Events  
D. CloudTrail Multi-Region Trails  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **CloudTrail Insights** áp dụng các thuật toán Machine Learning để tự động học hỏi mức độ hoạt động API bình thường (Baseline) của tài khoản và phát hiện các đợt bùng nổ bất thường (Anomalies) về tần suất gọi API hoặc tỷ lệ lỗi API.
- Giúp phát hiện nhanh các nguy cơ bảo mật như mã độc tự động nhân bản máy ảo, hoặc thông tin xác thực bị chiếm đoạt.

**Tài liệu tham khảo:** CloudTrail Insights, Anomaly Detection
</details>

---

### Câu hỏi 10
Một công ty cần lưu trữ các tệp CloudWatch Logs trong vòng 10 năm để đáp ứng yêu cầu tuân thủ kiểm toán định kỳ. Phương án lưu trữ nào sau đây là TỐI ƯU CHI PHÍ NHẤT?

A. Tiếp tục lưu trữ trong CloudWatch Logs với chính sách retention 10 năm  
B. Xuất (Export) logs sang Amazon S3, sau đó áp dụng S3 Lifecycle chuyển sang S3 Glacier Deep Archive  
C. Xuất logs sang Amazon S3 và dùng S3 Intelligent-Tiering  
D. Truyền phát log sang Kinesis Data Firehose rồi nạp vào Amazon Redshift  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Chi phí lưu trữ trực tiếp trên CloudWatch Logs rất đắt đỏ ($0.03/GB/tháng) nếu lưu trữ dài hạn nhiều năm.
- Giải pháp tối ưu chi phí nhất là xuất logs sang **Amazon S3**, sau đó dùng S3 Lifecycle Rule chuyển dữ liệu sang lớp lưu trữ **S3 Glacier Deep Archive** (với mức giá rẻ nhất thế giới: chỉ ~$0.00099/GB/tháng).

**Tài liệu tham khảo:** CloudWatch Logs Export, S3 Glacier Deep Archive, Cost Optimization
</details>

---

### Câu hỏi 11
Một đội ngũ phát triển cần truy vấn và phân tích nhanh nhật ký ứng dụng (ad-hoc log analysis) để gỡ lỗi một sự cố vừa xảy ra. Toàn bộ log đang được lưu trong CloudWatch Logs. Tính năng nào là PHÙ HỢP NHẤT?

A. CloudWatch Metrics  
B. CloudWatch Logs Insights  
C. CloudWatch Dashboards  
D. CloudWatch Alarms  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **CloudWatch Logs Insights** là công cụ truy vấn tương tác chuyên biệt được tích hợp sẵn:
  - Sử dụng ngôn ngữ truy vấn mạnh mẽ (gần giống SQL) để lọc, tìm kiếm theo biểu thức chính quy (Regex), đếm số lượng lỗi, tính phần trăm độ trễ percentile trực tiếp trên các Log Group.
  - Phản hồi kết quả cực nhanh chỉ trong vài giây.

**Tài liệu tham khảo:** CloudWatch Logs Insights, Log Analytics
</details>

---

### Câu hỏi 12
Một công ty muốn tự động khắc phục các tài nguyên không tuân thủ (Non-compliant resources). Ví dụ, khi một S3 bucket mới được tạo ra mà không có mã hóa, hệ thống phải tự động bật mã hóa cho bucket đó ngay lập tức. Giải pháp nào thực hiện được việc này?

A. AWS Config Rules kết hợp với tính năng Automatic Remediation sử dụng SSM Automation Documents  
B. CloudWatch Events kết hợp với hàm AWS Lambda  
C. AWS CloudTrail kết hợp với thông báo SNS  
D. Systems Manager State Manager  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Config Rules** liên tục đánh giá cấu hình tài nguyên. Khi phát hiện một tài nguyên vi phạm (như S3 chưa bật mã hóa), tính năng **Automatic Remediation** của AWS Config sẽ tự động gọi một **AWS Systems Manager (SSM) Automation Document** dựng sẵn (ví dụ: `AWS-EnableS3BucketEncryption`) để sửa lỗi cấu hình ngay lập tức mà không cần can thiệp thủ công.

**Tài liệu tham khảo:** AWS Config, Auto Remediation, SSM Automation
</details>

---

### Câu hỏi 13
Một Solutions Architect cần lưu trữ an toàn các thông tin cấu hình nhạy cảm như chuỗi kết nối và mật khẩu cơ sở dữ liệu để các máy ảo EC2 và hàm AWS Lambda truy xuất. Giải pháp phải hỗ trợ mã hóa bảo mật và theo dõi lịch sử các phiên bản (version history). Dịch vụ nào nên được sử dụng?

A. AWS Secrets Manager  
B. AWS Systems Manager Parameter Store  
C. Amazon S3 với versioning  
D. AWS Config  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Systems Manager Parameter Store** là dịch vụ lưu trữ cấu hình và thông tin bảo mật theo cấu trúc cây phân cấp:
  - Hỗ trợ loại dữ liệu `SecureString` được mã hóa bằng AWS KMS.
  - Tự động duy trì lịch sử các phiên bản (Version History) mỗi khi giá trị thay đổi.
  - Tích hợp mượt mà và hoàn toàn **miễn phí** ở Standard Tier cho các ứng dụng EC2, Lambda, CloudFormation.
  - *(Ghi chú: Secrets Manager cũng hỗ trợ nhưng tốn phí và thường chỉ dùng khi có yêu cầu tự động xoay vòng mật khẩu).*

**Tài liệu tham khảo:** Systems Manager Parameter Store, Secrets Management
</details>

---

### Câu hỏi 14
Một công ty vận hành ứng dụng phân tán trên nhiều AWS Region và muốn tạo một bảng điều khiển duy nhất (Unified Dashboard) hiển thị các chỉ số CloudWatch từ tất cả các Region đó. Điều này có thực hiện được không?

A. Không, CloudWatch Dashboards chỉ có phạm vi cục bộ trong từng Region  
B. Có, CloudWatch Dashboards hỗ trợ trực quan hóa các chỉ số đa vùng (Cross-Region Metrics)  
C. Có, nhưng chỉ áp dụng được với CloudWatch Logs chứ không hỗ trợ Metrics  
D. Có, nhưng bắt buộc phải dùng CloudWatch Events để gộp dữ liệu trước  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon CloudWatch Dashboards mang tính chất Toàn cầu (Global)**:
  - Cho phép người dùng thêm các đồ thị và widget đo lường từ nhiều AWS Region và thậm chí từ nhiều AWS Account khác nhau vào chung một Dashboard duy nhất.
  - Giúp quản trị viên có cái nhìn bao quát toàn diện về toàn bộ hệ thống phân tán toàn cầu.

**Tài liệu tham khảo:** CloudWatch Dashboards, Cross-Region Monitoring
</details>

---

### Câu hỏi 15
Đội vận hành cần thu thập siêu dữ liệu (metadata) của toàn bộ các máy ảo EC2 đang quản lý, bao gồm danh sách các phần mềm và phiên bản đã cài đặt, thông tin hệ điều hành chi tiết và cấu hình mạng IP. Tính năng nào của Systems Manager nên được sử dụng?

A. Systems Manager Session Manager  
B. Systems Manager Inventory  
C. Systems Manager Patch Manager  
D. Systems Manager Run Command  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Systems Manager Inventory** tự động thu thập siêu dữ liệu chi tiết từ các máy chủ được quản lý:
  - Danh sách phần mềm cài đặt, phiên bản OS, cấu hình card mạng mạng, bản cập nhật Windows Updates, file cấu hình.
  - Dữ liệu thu thập được có thể truy vấn và tổng hợp bằng Resource Data Sync về Amazon S3 để phân tích qua Amazon Athena.

**Tài liệu tham khảo:** Systems Manager Inventory, Metadata Collection
</details>

---

### Câu hỏi 16
Một công ty cần đảm bảo rằng các tệp nhật ký CloudTrail logs hoàn toàn không bị chỉnh sửa, xóa bớt hay giả mạo sau khi được ghi nhằm phục vụ kiểm toán tuân thủ pháp lý. Tính năng nào nên được kích hoạt?

A. CloudTrail Multi-Region Trails  
B. CloudTrail Log File Integrity Validation  
C. CloudTrail Insights  
D. CloudTrail Data Events  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **CloudTrail Log File Integrity Validation**:
  - Tự động tạo các file digest chứa chữ ký số và hàm băm SHA-256 sau mỗi giờ.
  - Cho phép kiểm tra và khẳng định chắc chắn 100% rằng các file log trên S3 không hề bị can thiệp, chỉnh sửa hay xóa bởi bất kỳ ai (kể cả quản trị viên có quyền ghi vào S3).

**Tài liệu tham khảo:** CloudTrail, Log Integrity, Compliance
</details>

---

### Câu hỏi 17
Một Solutions Architect cần xử lý dòng dữ liệu CloudWatch Logs theo thời gian thực (real-time) và chuyển tiếp các log đã lọc tới một ứng dụng phân tích dữ liệu chuyên sâu. Giải pháp nào nên được sử dụng?

A. Xuất logs định kỳ sang Amazon S3 và dùng Athena  
B. Sử dụng CloudWatch Logs Subscriptions kết nối tới Amazon Kinesis Data Streams  
C. Dùng CloudWatch Logs Insights với các truy vấn đã lập lịch  
D. Xuất logs sang S3 rồi dùng Lambda  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **CloudWatch Logs Subscriptions** cung cấp cơ chế truyền phát dữ liệu log theo thời gian thực (Real-time feed).
- Có thể chuyển tiếp dữ liệu log trực tiếp tới: **Amazon Kinesis Data Streams**, **Amazon Kinesis Data Firehose**, hoặc **AWS Lambda** để xử lý phân tích streaming ngay lập tức.
- Tính năng xuất sang S3 (Export to S3) là xử lý theo lô (Batch) và có độ trễ lớn (lên tới 12 giờ), không đáp ứng được yêu cầu thời gian thực.

**Tài liệu tham khảo:** CloudWatch Logs Subscriptions, Real-Time Processing
</details>

---

### Câu hỏi 18
Một công ty muốn theo dõi chính xác thời điểm một IAM Policy cụ thể được gắn vào một IAM Role, ai là người thực hiện, đồng thời muốn xem lại toàn bộ lịch sử các thay đổi cấu hình của Role đó theo thời gian. Sự kết hợp dịch vụ nào cung cấp khả năng này?

A. Chỉ cần dùng AWS CloudTrail  
B. Chỉ cần dùng AWS Config  
C. Kết hợp cả AWS CloudTrail và AWS Config  
D. Dùng IAM Access Analyzer  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **AWS CloudTrail** cung cấp thông tin: **AI** đã thực hiện thao tác gắn policy (`AttachRolePolicy`), vào **THỜI ĐIỂM NÀO**, từ IP nào.
- **AWS Config** cung cấp dòng thời gian thay đổi cấu hình tài nguyên (Configuration History) và trạng thái của Role đó trước và sau khi gắn policy.
- Hai dịch vụ này bổ trợ hoàn hảo cho nhau để mang lại khả năng quản trị và kiểm toán toàn diện.

**Tài liệu tham khảo:** CloudTrail vs Config, Configuration History
</details>

---

### Câu hỏi 19
Một ứng dụng yêu cầu duy trì trạng thái cấu hình mong muốn (Desired State Configuration) trên các máy ảo EC2, đảm bảo rằng một gói phần mềm bảo mật chuyên dụng luôn luôn được cài đặt và duy trì trạng thái đang chạy. Tính năng nào của Systems Manager nên được sử dụng?

A. Systems Manager Run Command  
B. Systems Manager State Manager  
C. Systems Manager Automation  
D. Systems Manager Patch Manager  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Systems Manager State Manager** là dịch vụ quản lý cấu hình trạng thái:
  - Định nghĩa các trạng thái mong muốn (Desired State) cho máy chủ (cài đặt phần mềm, cấu hình tường lửa, thiết lập dịch vụ).
  - Tự động áp dụng và định kỳ kiểm tra thực thi để đảm bảo máy chủ không bao giờ bị lệch cấu hình (Configuration Drift).
- Run Command dùng cho việc chạy lệnh 1 lần.

**Tài liệu tham khảo:** Systems Manager State Manager, Configuration Management
</details>

---

### Câu hỏi 20
Một công ty cần thực hiện điều tra sự cố an ninh bằng cách chạy các câu lệnh truy vấn phức tạp trên kho dữ liệu nhật ký CloudTrail logs kéo dài suốt 5 năm. Đâu là giải pháp HIỆU QUẢ VÀ TỐI ƯU NHẤT?

A. Tải toàn bộ log từ S3 về máy tính cục bộ rồi dùng tool xử lý  
B. Dùng Amazon Athena để truy vấn log trên S3  
C. Sử dụng AWS CloudTrail Lake để truy vấn log bằng chuẩn SQL  
D. Nhập toàn bộ dữ liệu vào Elasticsearch  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **AWS CloudTrail Lake** là tính năng hồ dữ liệu kiểm toán được quản lý hoàn toàn dành riêng cho CloudTrail:
  - Cho phép lưu giữ dữ liệu nhật ký bất biến lên đến 7 năm.
  - Tích hợp sẵn công cụ truy vấn chuẩn SQL mà không cần thiết lập hạ tầng Athena hay ETL phức tạp.
  - Tự động tổng hợp dữ liệu từ nhiều tài khoản và nhiều Region.

**Tài liệu tham khảo:** CloudTrail Lake, Log Query and Analysis
</details>

---

## Tổng kết Chương Giám Sát và Quản Trị (Monitoring)

**Tổng số câu hỏi**: 20  
**Các chủ đề đã bao phủ**:
- Amazon CloudWatch (Metrics, Detailed Monitoring, Custom Metrics, CloudWatch Unified Agent cho RAM/Disk)
- CloudWatch Alarms (Trạng thái OK/ALARM, Tích hợp SNS và Auto Scaling)
- CloudWatch Logs (Log Groups, Metric Filters đếm lỗi, Logs Insights truy vấn)
- AWS CloudTrail (API Auditing, Who/What/When, Log File Integrity Validation, Insights phát hiện bất thường, CloudTrail Lake)
- AWS Config (Configuration History, Managed Rules, Automatic Remediation qua SSM Automation, Config Aggregator)
- AWS Systems Manager (Session Manager SSH không cần port 22, Run Command, Patch Manager, Inventory, State Manager, Parameter Store)
- AWS X-Ray (Truy vết phân tán Microservices, Service Map)
- AWS Health Dashboard (Personal Health Dashboard vs Service Health Dashboard)
