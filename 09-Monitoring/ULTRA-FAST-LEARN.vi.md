# 09: Giám Sát và Quản Trị (Monitoring & Management) - Tóm tắt Siêu Tốc 🚀

## Amazon CloudWatch

### Chỉ Số Đo Lường (CloudWatch Metrics)
- **Tự động thu thập từ các dịch vụ AWS**: CPU Utilization, Network I/O, Disk I/O, Status Checks.
- **Tần suất mặc định (Basic Monitoring)**: 5 phút một lần.
- **Giám sát chi tiết (Detailed Monitoring)**: 1 phút một lần (có tính thêm phí).
- **Custom Metrics**: Đẩy qua API `PutMetricData`, hỗ trợ độ phân giải cao tới **1 giây (High-Resolution Metrics)**.
- **Bộ nhớ RAM của EC2 (Memory/RAM)**: **KHÔNG ĐƯỢC THU THẬP MẶC ĐỊNH** (bắt buộc phải cài đặt **CloudWatch Unified Agent** lên EC2).

### Cảnh Báo (CloudWatch Alarms)
- **3 trạng thái**: `OK` (Bình thường), `ALARM` (Vượt ngưỡng vi phạm), `INSUFFICIENT_DATA` (Thiếu dữ liệu để đánh giá).
- **Chu kỳ đánh giá**: Từ 10 giây đến 1 ngày.
- **Hành động phản ứng (Actions)**: Gửi thông báo qua Amazon SNS, kích hoạt chính sách Auto Scaling, hoặc thực hiện hành động EC2 (Dừng, Xóa, Khởi động lại, Phục hồi máy ảo).
- **Composite Alarms**: Kết hợp nhiều cảnh báo bằng toán tử logic AND / OR để giảm thiểu cảnh báo ảo (Alarm Fatigue).

### Nhật Ký Hoạt Động (CloudWatch Logs)
- **Log Groups**: Nhóm chứa các luồng log (ví dụ nhóm log của 1 ứng dụng).
- **Log Streams**: Dòng log tuần tự phát sinh từ 1 nguồn cụ thể (1 instance, 1 container).
- **Thời gian lưu trữ (Retention)**: Tùy chỉnh từ 1 ngày đến 10 năm (hoặc Không bao giờ hết hạn).
- **Subscription Filters**: Truyền phát log thời gian thực sang AWS Lambda, Kinesis Data Streams, hoặc Kinesis Data Firehose.
- **Metric Filters**: Trích xuất các mẫu văn bản từ file log để tạo thành chỉ số số học (ví dụ: đếm số lần xuất hiện mã lỗi HTTP 500).
- **CloudWatch Logs Insights**: Ngôn ngữ truy vấn tương tác mạnh mẽ giúp tìm kiếm và phân tích log nhanh chóng.

### CloudWatch Unified Agent
- Công cụ phần mềm cài đặt trực tiếp trên máy chủ EC2 hoặc máy chủ on-premises.
- Thu thập đồng thời cả **Metrics chuyên sâu** (sử dụng RAM, dung lượng phân vùng ổ đĩa disk space, tiến trình, netstat) và **Logs ứng dụng/hệ thống** (syslog, IIS logs).

### Bảng Điều Khiển (CloudWatch Dashboards)
- Trực quan hóa các chỉ số đồ họa tập trung.
- Phạm vi **Toàn cầu (Global)**: Có thể kéo các chỉ số từ nhiều AWS Region khác nhau về chung một Dashboard.
- Cung cấp miễn phí 3 dashboards (tối đa 50 chỉ số).

### Amazon EventBridge (Trước đây là CloudWatch Events)
- Phản ứng với các sự kiện trạng thái từ các dịch vụ AWS.
- Hỗ trợ lập lịch tự động bằng biểu thức Cron / Rate.
- Định tuyến sự kiện tới hơn 20+ dịch vụ đích (Lambda, SQS, SNS, Step Functions...).

---

## AWS CloudTrail
- Dịch vụ **ghi nhật ký kiểm toán toàn bộ cuộc gọi API** (Audit, Governance, Compliance).
- Trả lời 4 câu hỏi: **AI (Who) - LÀM GÌ (What) - VÀO LÚC NÀO (When) - TỪ ĐÂU (Where/IP)**.
- **Event History**: Tra cứu miễn phí lịch sử sự kiện trong 90 ngày gần nhất.
- **Trails**: Gửi log lưu trữ dài hạn vào Amazon S3 hoặc CloudWatch Logs.
- **Management Events**: Thao tác mặt phẳng quản trị (CreateInstance, DeleteBucket) - miễn phí cho trail đầu tiên.
- **Data Events**: Chi tiết thao tác dữ liệu mặt phẳng dữ liệu (S3 GetObject, Lambda invoke) - có tính phí.
- **CloudTrail Insights**: Sử dụng ML để tự động phát hiện các đợt bùng nổ gọi API bất thường.

---

## AWS Config
- Dịch vụ **kiểm toán cấu hình và theo dõi sự tuân thủ** của toàn bộ tài nguyên AWS.
- Ghi lại dòng thời gian thay đổi cấu hình tài nguyên (Configuration History).
- Đánh giá mức độ tuân thủ dựa trên **Config Rules** (Managed Rules hoặc Custom Rules qua Lambda).
- Hỗ trợ **Tự động khắc phục (Remediation)** thông qua Systems Manager Automation.
- Có tính phí: Tính theo số lượng Configuration Items được ghi nhận và số lần đánh giá Rule.

---

## Bảng So Sánh CloudWatch vs CloudTrail vs AWS Config
| Dịch vụ | Đối tượng giám sát chính | Câu hỏi cốt lõi | Ca sử dụng tiêu biểu |
|---|---|---|---|
| **Amazon CloudWatch** | Chỉ số hiệu năng (Metrics) & Tệp Logs | Hệ thống hoạt động ra sao? Có bị nghẽn không? | Đo tải CPU/RAM, kích hoạt cảnh báo Alarm, xem log lỗi |
| **AWS CloudTrail** | Các cuộc gọi API của tài khoản | **AI** đã làm điều này, vào thời điểm nào? | Kiểm toán an ninh, truy vết kẻ xâm nhập, điều tra sự cố |
| **AWS Config** | Lịch sử cấu hình tài nguyên | Tài nguyên có **TUÂN THỦ** đúng chuẩn không? | Phát hiện S3 mở public, kiểm tra ổ đĩa chưa mã hóa |

---

## AWS X-Ray
- Dịch vụ **truy vết phân tán (Distributed Tracing)**.
- Theo dõi các yêu cầu người dùng từ đầu đến cuối xuyên suốt các kiến trúc microservices.
- **Service Map**: Bản đồ trực quan thể hiện mối liên hệ và thời gian phản hồi giữa các service.
- **Segments & Subsegments**: Đo lường chi tiết thời gian thực thi của từng đoạn code và từng lời gọi dịch vụ ngoài.
- **Annotations**: Cặp khóa-giá trị được đánh chỉ mục để lọc và tìm kiếm.
- **Sampling (Lấy mẫu)**: Cho phép chỉ truy vết một tỷ lệ % request nhất định để tối ưu hóa chi phí.
- **Ca sử dụng**: Tìm điểm nghẽn hiệu năng (bottleneck) và khoanh vùng chính xác service phát sinh lỗi/ngoại lệ.

---

## AWS Trusted Advisor
- Dịch vụ tư vấn các khuyến nghị thực hành tốt nhất (Best Practice Recommendations) dựa trên 5 trụ cột:
  1. **Tối ưu hóa Chi phí (Cost Optimization)**
  2. **Hiệu năng (Performance)**
  3. **Bảo mật (Security)**
  4. **Khả năng Chịu lỗi (Fault Tolerance)**
  5. **Giới hạn Dịch vụ (Service Limits)**
- **Gói Hỗ trợ Cơ bản / Developer**: Cung cấp miễn phí 7 kiểm tra cốt lõi (S3 bucket công khai, cổng Security Group hở, MFA trên Root, hạn mức service...).
- **Gói Hỗ trợ Business / Enterprise**: Cung cấp toàn bộ hơn 100+ khuyến nghị kiểm tra chi tiết và truy cập qua API.

---

## AWS Systems Manager (SSM)
- Nền tảng quản lý tập trung toàn diện cho các máy chủ EC2 và máy chủ on-premises (yêu cầu cài đặt **SSM Agent**).
- **Session Manager**: Cung cấp quyền truy cập Shell bảo mật vào máy ảo thông qua trình duyệt hoặc CLI **mà không cần mở cổng SSH (port 22)**, không cần Public IP và không cần quản trị SSH Key Pair. Toàn bộ phiên làm việc đều được CloudTrail ghi nhật ký.
- **Run Command**: Thực thi các lệnh hoặc script đồng thời trên hàng trăm máy chủ một cách an toàn mà không cần đăng nhập SSH.
- **Patch Manager**: Tự động hóa quét và cài đặt các bản vá lỗi hệ điều hành theo lịch bảo trì (Maintenance Windows).
- **Parameter Store**: Lưu trữ cấu hình ứng dụng và khóa bí mật theo cấu trúc phân cấp, hỗ trợ kiểu dữ liệu SecureString mã hóa bằng KMS (miễn phí ở Standard Tier).
- **State Manager**: Định nghĩa và duy trì cấu hình trạng thái mong muốn cho hệ điều hành.

---

## Bảng Điều Khiển Tình Trạng Sức Khỏe AWS (Health Dashboards)
- **AWS Health Dashboard (Trước đây là Personal Health Dashboard)**: Cung cấp thông tin cảnh báo cá nhân hóa về các sự cố hạ tầng AWS có ảnh hưởng trực tiếp tới các tài nguyên đang chạy trong **chính tài khoản AWS của bạn**, kèm theo lịch bảo trì dự kiến.
- **AWS Service Health Dashboard**: Trang web công khai hiển thị tình trạng hoạt động chung của toàn bộ các dịch vụ AWS trên toàn thế giới (không mang tính cá nhân hóa).

---

## Mẹo Nhanh Làm Bài Thi (Quick Exam Tips)
- Muốn theo dõi **Memory (RAM)** hoặc **Disk Space** trên EC2 $\rightarrow$ Bắt buộc chọn **CloudWatch Unified Agent**.
- Muốn truy cập EC2 bảo mật không cần mở cổng 22 $\rightarrow$ Chọn **SSM Session Manager**.
- Muốn theo dõi độ trễ xuyên suốt Microservices $\rightarrow$ Chọn **AWS X-Ray**.
- Muốn tự động sửa cấu hình tài nguyên vi phạm $\rightarrow$ Chọn **AWS Config Remediation**.
- Muốn xem ai đã xóa tài nguyên $\rightarrow$ Tra cứu **AWS CloudTrail**.
- **Detailed Monitoring**: Thu thập metric mỗi 1 phút (so với 5 phút mặc định).
