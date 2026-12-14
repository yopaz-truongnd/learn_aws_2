# Module 09: Giám Sát Và Quản Lý (Monitoring & Management)

## Tổng Quan
Các dịch vụ giám sát và quản lý giúp bạn theo dõi hiệu năng, phát hiện sự cố và duy trì tuân thủ. Module này trình bày CloudWatch, CloudTrail, Config và Systems Manager.

## Mục Tiêu Học Tập
- Giám sát ứng dụng bằng CloudWatch
- Theo dõi lời gọi API bằng CloudTrail
- Đảm bảo tuân thủ bằng AWS Config
- Quản lý tài nguyên bằng Systems Manager
- Tối ưu với Trusted Advisor

---

## 1. Amazon CloudWatch

### CloudWatch là gì?
- Dịch vụ **giám sát và quan sát (observability)**
- Thu thập và theo dõi **metric**
- Thu thập và giám sát **file log**
- Đặt **alarm** và tự động hành động
- Trực quan hoá bằng **dashboard**

### CloudWatch Metrics

**Metric của dịch vụ AWS (có tự động)**
- EC2: CPU, Network, Disk, Status Check
- EBS: thao tác đọc/ghi
- S3: metric của bucket
- RDS: số kết nối database, CPU
- Lambda: số lần gọi, thời gian chạy, lỗi
- **Giám sát mặc định**: chu kỳ 5 phút
- **Detailed monitoring**: chu kỳ 1 phút (tính thêm phí)

**Custom Metric**
- Tự đẩy metric bằng API PutMetricData
- **Standard resolution**: chu kỳ 1 phút
- **High resolution**: chu kỳ 1 giây
- Ví dụ: metric ứng dụng, metric kinh doanh

**Metric bộ nhớ của EC2**
- **KHÔNG có mặc định** (chỉ có CPU, network, disk)
- Phải cài **CloudWatch Agent** để gửi metric bộ nhớ

### CloudWatch Alarm

**Trạng thái alarm**
- **OK**: trong ngưỡng
- **ALARM**: vượt ngưỡng
- **INSUFFICIENT_DATA**: chưa đủ dữ liệu

**Hành động khi alarm**
- **Auto Scaling**: scale EC2 instance
- **EC2 Action**: stop, terminate, reboot, recover
- **SNS**: gửi thông báo

**Composite Alarm**
- Kết hợp nhiều alarm bằng logic AND/OR
- Giảm nhiễu cảnh báo

### CloudWatch Logs

**Log Group**: tập hợp các log stream (ví dụ /aws/lambda/my-function)  
**Log Stream**: chuỗi log event (ví dụ theo instance ID)  
**Log Event**: từng dòng log kèm thời gian  

**Nguồn log**
- **SDK**: log ứng dụng
- **CloudWatch Logs Agent**: EC2, on-premises
- **Elastic Beanstalk**: log ứng dụng
- **ECS**: log container
- **Lambda**: log function
- **VPC Flow Logs**: lưu lượng mạng
- **API Gateway**: log request API
- **CloudTrail**: lời gọi API (qua bộ lọc)
- **Route 53**: truy vấn DNS

**Thời gian lưu**
- Từ **không bao giờ hết hạn** đến **10 năm**
- Mặc định: không hết hạn
- Xuất được sang S3

**CloudWatch Logs Insights**
- **Truy vấn và phân tích** dữ liệu log
- Có ngôn ngữ truy vấn riêng
- Ví dụ: tìm lỗi, đếm sự kiện, tính percentile

**Metric Filter**
- Tạo metric từ dữ liệu log
- Ví dụ: đếm số lần xuất hiện "ERROR"
- Kích hoạt alarm theo mẫu trong log

**Log Subscription**
- Xử lý log thời gian thực
- Đích:
  - **Kinesis Data Streams**: xử lý thời gian thực
  - **Kinesis Data Firehose**: S3, Redshift
  - **Lambda**: xử lý tuỳ biến
- Hỗ trợ subscription chéo tài khoản

### CloudWatch Agent
- **Thu log và metric** từ EC2 và on-premises
- Metric cấp hệ thống (bộ nhớ, dung lượng đĩa, tiến trình)
- Lưu cấu hình tập trung trong **SSM Parameter Store**
- **Unified Agent**: cả metric và log

### CloudWatch Dashboard
- **Trực quan hoá metric** và log
- **Góc nhìn toàn cục**: nhiều Region, nhiều tài khoản
- **Dashboard tự động**: theo dịch vụ (EC2, Lambda...)
- Thêm được widget đồ thị, số, văn bản
- **Giá**: miễn phí 3 dashboard (tối đa 50 metric), sau đó $3/dashboard/tháng

### CloudWatch Events (nay là EventBridge)
- Xem Module 08: EventBridge
- Lập lịch cron job
- Phản ứng với sự kiện dịch vụ AWS

---

## 2. AWS CloudTrail

### CloudTrail là gì?
- Dịch vụ phục vụ **quản trị, tuân thủ, kiểm toán**
- **Ghi lại lời gọi API** trong tài khoản AWS
- **Ai, làm gì, khi nào, ở đâu**
- Bật mặc định (lịch sử 90 ngày)

### Loại sự kiện của CloudTrail

**Management Event**
- Thao tác trên tài nguyên AWS
- Ví dụ: tạo EC2, sửa security group, gắn IAM policy
- **Read Event**: thao tác đọc (List, Describe, Get)
- **Write Event**: thao tác thay đổi (Create, Delete, Update)
- **Bật mặc định**

**Data Event**
- Thao tác trên dữ liệu bên trong tài nguyên
- Ví dụ: thao tác trên object S3, lượt gọi Lambda
- **Khối lượng lớn** (mặc định tắt)
- Ghi được: thao tác object S3, lượt chạy Lambda

**Insights Event**
- Phát hiện **hoạt động bất thường**
- Dùng machine learning
- Ví dụ: hành động IAM tăng đột biến, cấp phát tài nguyên tăng vọt
- **Tính năng trả phí**

### Tính năng của CloudTrail

**Trail**
- Cấu hình loại sự kiện cần ghi
- Chuyển vào **S3 bucket** (có mã hoá)
- Tuỳ chọn: gửi sang **CloudWatch Logs**
- **Multi-region** hoặc **một Region**
- **Organization trail**: mọi tài khoản trong AWS Organizations

**Log File Integrity Validation**
- Đảm bảo log không bị sửa
- Dùng chữ ký số

**CloudTrail Lake**
- **Truy vấn log CloudTrail** bằng SQL
- Lưu sự kiện tới **7 năm**
- Gom log từ nhiều tài khoản/Region

### CloudTrail và CloudWatch

| Tính năng | CloudTrail | CloudWatch |
|-----------|-----------|------------|
| **Mục đích** | Kiểm toán lời gọi API | Giám sát hiệu năng |
| **Dữ liệu** | AI làm GÌ, KHI NÀO | Metric, log, sự kiện |
| **Trường hợp dùng** | Bảo mật, tuân thủ | Hiệu năng, gỡ lỗi |
| **Ví dụ** | Ai đã terminate EC2? | CPU có cao không? |

---

## 3. AWS Config

### AWS Config là gì?
- **Ghi lại và đánh giá** cấu hình tài nguyên
- **Kiểm toán tuân thủ**
- **Lịch sử cấu hình** và theo dõi thay đổi
- **Giám sát liên tục**

### Tính năng của AWS Config

**Configuration Recorder**
- Ghi cấu hình tài nguyên theo thời gian
- Lưu vào S3
- Gửi thông báo qua SNS được

**Configuration Item**
- Ảnh chụp tài nguyên tại một thời điểm
- Gồm: metadata, thuộc tính, quan hệ, cấu hình

**Configuration History**
- Xem cấu hình tài nguyên theo thời gian
- Dòng thời gian các thay đổi

**Configuration Snapshot**
- Tập hợp mọi configuration item
- Gửi về S3

### Config Rule

**AWS Managed Rule** (hơn 190)
- Rule có sẵn cho các best practice phổ biến
- Ví dụ:
  - `encrypted-volumes`: EBS volume có được mã hoá không
  - `s3-bucket-public-read-prohibited`: S3 bucket có bị công khai không
  - `iam-password-policy`: kiểm tra password policy của IAM

**Custom Rule**
- Lambda function đánh giá tuân thủ
- Chạy khi cấu hình thay đổi hoặc theo chu kỳ

**Remediation (khắc phục)**
- **Tự động khắc phục** bằng SSM Automation Document
- Ví dụ: EBS chưa mã hoá → xoá volume (rủi ro!)
- Cấu hình được số lần thử lại

### Config Aggregator
- Gom dữ liệu Config từ **nhiều tài khoản và Region**
- Xem tình trạng tuân thủ tập trung

### Config và CloudTrail

| Tính năng | Config | CloudTrail |
|-----------|--------|-----------|
| **Trọng tâm** | Cấu hình tài nguyên | Lời gọi API |
| **Câu hỏi** | Nó đang trông thế nào? | Ai đã thay đổi? |
| **Dữ liệu** | Trạng thái cấu hình | Chi tiết lời gọi API |
| **Ví dụ** | SG có mở port 22 không? | Ai đã mở port 22? |

---

## 4. AWS Systems Manager (SSM)

### Systems Manager là gì?
- **Trung tâm vận hành** cho tài nguyên AWS
- Quản lý server **EC2 và on-premises**
- Vá lỗi, cấu hình, tự động hoá
- **Dịch vụ hybrid** (AWS + on-premises)

### Tính năng chính của SSM

#### Session Manager
- **Truy cập shell an toàn** vào EC2
- **Không cần SSH key, bastion host hay mở port**
- Log phiên gửi về S3 hoặc CloudWatch
- Kiểm soát bằng quyền IAM
- **Có audit trail** cho mọi phiên

#### Patch Manager
- **Tự động vá** hệ điều hành và ứng dụng
- **Patch baseline**: cài bản vá nào
- **Maintenance window**: vá lúc nào
- **Patch group**: nhóm instance để vá
- Báo cáo tuân thủ

#### Run Command
- **Chạy lệnh** trên các managed instance
- Không cần SSH
- Có **kiểm soát tốc độ** và **kiểm soát lỗi**
- Lịch sử lệnh ghi trong CloudTrail
- Ví dụ: cài phần mềm, chạy script, thu log

#### State Manager
- **Duy trì trạng thái mong muốn** của instance
- **Association**: gắn cấu hình vào instance
- Ví dụ: đảm bảo antivirus được cài và đang chạy

#### Parameter Store
- **Nơi lưu an toàn** cho cấu hình và secret
- (Đã trình bày ở Module 07: Security)
- **Lưu phân cấp**: `/app/db/password`
- Tích hợp với CloudFormation, Lambda...
- **Standard**: miễn phí, 4 KB, 10.000 parameter
- **Advanced**: $0.05/parameter, 8 KB, hơn 100.000 parameter

#### Inventory
- **Thu thập metadata** từ managed instance
- Hệ điều hành, ứng dụng, cấu hình mạng
- Truy vấn và xem trên dashboard Inventory

#### Automation
- **Tự động hoá việc thường làm**
- **Runbook** (Automation Document)
- Ví dụ: tạo AMI, vá instance, khởi động lại dịch vụ
- Tích hợp với Config để tự khắc phục

#### Fleet Manager
- **Xem tập trung** các managed instance
- Duyệt file system
- Bộ đếm hiệu năng
- Trình sửa Windows registry

---

## 5. AWS Trusted Advisor

### Trusted Advisor là gì?
- **Khuyến nghị theo best practice**
- Hướng dẫn theo thời gian thực
- **Năm nhóm**:
  1. **Cost Optimization**: giảm chi phí
  2. **Performance**: cải thiện hiệu năng
  3. **Security**: bịt lỗ hổng bảo mật
  4. **Fault Tolerance**: tăng tính sẵn sàng
  5. **Service Limits**: kiểm tra quota

### Theo gói Support

**Basic/Developer Support**
- **7 kiểm tra cốt lõi** (miễn phí):
  - Quyền của S3 bucket
  - Security group - port cụ thể mở không giới hạn
  - Việc dùng IAM
  - MFA cho tài khoản root
  - EBS snapshot công khai
  - RDS snapshot công khai
  - Service limit (50 kiểm tra)

**Business/Enterprise Support**
- **Toàn bộ kiểm tra** (hơn 115)
- **Tích hợp CloudWatch**
- **Truy cập bằng lập trình** qua AWS Support API
- **Email thông báo hằng tuần**

### Thông báo của Trusted Advisor
- Đặt CloudWatch Events khi trạng thái đổi
- Tự động hành động theo khuyến nghị

---

## 6. AWS Health (Personal Health Dashboard)

### AWS Health là gì?
- **Góc nhìn riêng** về tình trạng dịch vụ AWS
- Cảnh báo sự kiện ảnh hưởng tới tài nguyên của bạn
- **Thông báo chủ động**
- **Hướng dẫn khắc phục**

### Tính năng của AWS Health

**Service Health Dashboard**
- Tình trạng chung của dịch vụ AWS (công khai)
- Thông tin lịch sử

**Personal Health Dashboard**
- Góc nhìn riêng cho tài nguyên CỦA BẠN
- Cảnh báo về:
  - Bảo trì theo lịch
  - Dịch vụ suy giảm
  - Vấn đề riêng của tài khoản

**Tích hợp EventBridge**
- Tự động phản ứng với sự kiện Health
- Ví dụ: EC2 sắp bảo trì → tạo snapshot

---

## 7. Amazon EventBridge (tích hợp giám sát)

### EventBridge cho giám sát
- Phản ứng với CloudWatch alarm
- Phản ứng với sự kiện AWS Health
- Phản ứng với kiểm tra của Trusted Advisor
- Kích hoạt tự động khắc phục

Ví dụ: CloudWatch Alarm → EventBridge → Lambda → sửa sự cố

---

## Best Practice Giám Sát

### Giám sát ứng dụng
✅ **CloudWatch Metrics**: theo dõi hiệu năng  
✅ **CloudWatch Logs**: tập trung log  
✅ **CloudWatch Alarms**: cảnh báo sự cố  
✅ **X-Ray**: truy vết phân tán (không đi sâu)  

### Giám sát bảo mật
✅ **CloudTrail**: mọi lời gọi API  
✅ **Config**: tuân thủ của tài nguyên  
✅ **GuardDuty**: phát hiện mối đe doạ  
✅ **Security Hub**: gom phát hiện  

### Giám sát vận hành
✅ **Systems Manager**: vá lỗi và cấu hình  
✅ **Trusted Advisor**: kiểm tra best practice  
✅ **AWS Health**: sự kiện tình trạng dịch vụ  

---

## Câu Hỏi Luyện Tập

**Q1.** Dịch vụ nào ghi lại lời gọi API trong tài khoản AWS?
- A. CloudWatch
- B. CloudTrail
- C. AWS Config
- D. X-Ray

**Đáp án**: B

**Q2.** Làm sao thu metric bộ nhớ từ EC2 instance?
- A. Bật detailed monitoring
- B. Cài CloudWatch Agent
- C. Dùng CloudTrail
- D. Metric bộ nhớ có tự động

**Đáp án**: B

**Q3.** Dịch vụ nào giúp kiểm tra EBS volume có được mã hoá không?
- A. CloudWatch
- B. CloudTrail
- C. AWS Config
- D. Inspector

**Đáp án**: C

**Q4.** Event History của CloudTrail giữ sự kiện trong bao lâu?
- A. 30 ngày
- B. 60 ngày
- C. 90 ngày
- D. 180 ngày

**Đáp án**: C

---

## Điểm Cần Nhớ

✅ CloudWatch giám sát metric và log, CloudTrail ghi lời gọi API  
✅ Cần CloudWatch Agent để có metric bộ nhớ/đĩa của EC2  
✅ Config theo dõi cấu hình và tuân thủ của tài nguyên  
✅ Systems Manager cho việc vận hành (vá lỗi, tự động hoá, truy cập an toàn)  
✅ Session Manager giúp bỏ bastion host và SSH key  
✅ Trusted Advisor đưa khuyến nghị best practice  
✅ CloudTrail ghi AI làm GÌ, Config cho thấy tài nguyên trông THẾ NÀO  
✅ Dùng CloudWatch Logs Insights để phân tích log  
✅ EventBridge nối giám sát với tự động hoá  
✅ Luôn bật CloudTrail ở mọi Region vì bảo mật  

---

**Module trước**: [Module 08: Application Integration](../08-Application-Integration/README.md)  
**Module tiếp theo**: [Module 10: Migration & Transfer](../10-Migration/README.md)
