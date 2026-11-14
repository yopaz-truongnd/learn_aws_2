# ⚡ Học Nhanh - Giám Sát và Quản Trị (Monitoring & Management)

> **Thời gian hoàn thành**: 45-60 phút | **Trọng số bài thi**: ~10-15%

## 🎯 Các Khái Niệm Bắt Buộc Phải Biết (5 Phút)

### Bộ Lựa Chọn Dịch Vụ Giám Sát (CCTXE)
```
CHỈ SỐ HIỆU NĂNG & CẢNH BÁO? → Amazon CloudWatch
GHI NHẬT KÝ CUỘC GỌI API? → AWS CloudTrail
ĐÁNH GIÁ SỰ TUÂN THỦ CẤU HÌNH? → AWS Config
TRUY VẾT PHÂN TÁN MICROSERVICES? → AWS X-Ray
TỰ ĐỘNG HÓA VẬN HÀNH? → AWS Systems Manager, Amazon EventBridge
```

**Mẹo ghi nhớ**: *"CloudWatch Watches, CloudTrail Tracks, Config Checks, X-Ray eXamines"*

---

## 📊 Bảng Tra Cứu Nhanh

### Phân biệt Bộ Ba Giám Sát Cốt Lõi
| Câu hỏi cần trả lời | Dịch vụ tương ứng | Dữ liệu thu thập |
|---|---|---|
| "Hệ thống / Ứng dụng đang chạy thế nào?" | **Amazon CloudWatch** | Chỉ số hiệu năng (Metrics), Nhật ký (Logs), Cảnh báo (Alarms) |
| "AI đã làm điều gì, vào lúc nào?" | **AWS CloudTrail** | Lịch sử cuộc gọi API, hành động của người dùng/dịch vụ |
| "Tài nguyên có tuân thủ đúng chuẩn không?" | **AWS Config** | Lịch sử thay đổi cấu hình, trạng thái tuân thủ rule |
| "Điểm nghẽn độ trễ / lỗi nằm ở microservice nào?" | **AWS X-Ray** | Bản đồ dịch vụ, vết luồng phân tán (Request Traces) |

### Ma trận So Sánh Chi Tiết
| Dịch vụ | Mục đích chính | Định dạng dữ liệu | Thời gian lưu trữ |
|---|---|---|---|
| **CloudWatch Metrics** | Giám sát hiệu năng hệ thống | Chuỗi thời gian số học (Time-series) | 15 tháng |
| **CloudWatch Logs** | Thu thập và phân tích log tập trung | Văn bản log thô, JSON | Tùy chỉnh (1 ngày đến vô hạn) |
| **CloudWatch Alarms** | Cảnh báo khi vượt ngưỡng | Trạng thái (OK, ALARM, INSUFFICIENT) | Không áp dụng |
| **AWS CloudTrail** | Kiểm toán an ninh và truy vết | Sự kiện JSON | 90 ngày miễn phí (Event History) |
| **AWS Config** | Kiểm toán tuân thủ cấu hình | Bản chụp cấu hình (Snapshots) | Tùy chỉnh lưu trữ trên S3 |
| **AWS X-Ray** | Khắc phục sự cố vi dịch vụ | Dữ liệu dấu vết (Traces/Segments) | 30 ngày |

---

## 🔥 Các Chủ Đề Nóng Thường Gặp Trong Đề Thi

### 1. Kiến thức Cốt lõi về Amazon CloudWatch
```
METRICS (Theo dõi chỉ số gì?)
├── Chỉ số mặc định (Miễn phí, chu kỳ 5 phút/lần)
│   └── EC2: CPUUtilization, NetworkIn/Out, DiskRead/Write, StatusCheckFailed
├── Custom Metrics (Có tính phí, chu kỳ tùy chỉnh tới 1 giây)
│   └── Tỷ lệ sử dụng RAM/Memory, dung lượng ổ đĩa Disk Space, chỉ số ứng dụng
└── Detailed Monitoring (Thu thập mỗi 1 phút/lần, có tính phí thêm)

ALARMS (Cảnh báo khi nào?)
├── OK: Chỉ số nằm trong ngưỡng an toàn bình thường.
├── ALARM: Chỉ số vượt quá ngưỡng định nghĩa.
├── INSUFFICIENT_DATA: Không đủ dữ liệu để đánh giá.
└── Hành động phản ứng: Gửi tin nhắn qua SNS, kích hoạt Auto Scaling, hoặc hành động EC2.

LOGS (Nhật ký tập trung)
├── Log Groups: Nhóm log theo ứng dụng/môi trường.
├── Log Streams: Luồng log từ từng máy ảo/container cụ thể.
├── Metric Filters: Trích xuất mẫu lỗi từ log để tạo ra Metric đếm số lượng lỗi.
├── Logs Insights: Ngôn ngữ truy vấn tương tác để tra cứu log nhanh.
└── Export to S3: Xuất log lưu trữ dài hạn giá rẻ.
```

**Mẹo nhớ**: *"MALE" = Metrics, Alarms, Logs, Events*

---

### 2. Các Chỉ Số EC2 - Điểm Bẫy Cực Kỳ Phổ Biến
```
CÁC CHỈ SỐ MẶC ĐỊNH CỦA EC2 (Miễn phí, 5 phút/lần):
✅ CPUUtilization (Mức độ sử dụng CPU)
✅ NetworkIn / NetworkOut (Lưu lượng mạng vào/ra)
✅ DiskReadOps / DiskWriteOps (Tần suất đọc/ghi ổ đĩa gắn trực tiếp)
✅ StatusCheckFailed (Kiểm tra trạng thái phần cứng và hệ điều hành)

CÁC CHỈ SỐ KHÔNG CÓ SẴN MẶC ĐỊNH (Bắt buộc phải cài CloudWatch Agent):
❌ Mức độ sử dụng RAM (Memory Utilization)
❌ Dung lượng trống của phân vùng ổ cứng (Disk Space / Disk Utilization)
❌ Dung lượng bộ nhớ ảo Swap
❌ Số lượng tiến trình đang chạy (Process Count)
```

---

### 3. Phân Loại Sự Kiện Trong AWS CloudTrail
```
CÁC LOẠI SỰ KIỆN GHI NHẬN:
├── Management Events (Mặt phẳng quản trị - Control Plane)
│   └── Ghi nhận: CreateBucket, TerminateInstances, AttachRolePolicy...
│   └── Miễn phí cho 1 bản Trail đầu tiên.
├── Data Events (Mặt phẳng dữ liệu - Data Plane)
│   └── Ghi nhận: S3 GetObject, PutObject, Lambda function invoke...
│   └── Mặc định TẮT (phải bật thủ công, CÓ TÍNH THÊM PHÍ).
└── Insights Events (Phát hiện bất thường bằng ML)
    └── Tự động cảnh báo khi có đợt tăng vọt gọi API bất thường.

CƠ CHẾ PHÂN PHÁT VÀ BẢO TOÀN:
├── Event History: Tra cứu nhanh trên AWS Console trong 90 ngày (Miễn phí).
├── Multi-Region Trail: Tự động ghi nhận sự kiện trên tất cả các Region và gửi về S3.
└── Log File Integrity Validation: Sử dụng hàm băm SHA-256 để chống giả mạo file log.
```

---

### 4. Quy Tắc Tuân Thủ AWS Config Rules
```
PHÂN LOẠI RULES:
├── AWS Managed Rules: Hơn 200+ quy tắc dựng sẵn của AWS
│   ├── s3-bucket-public-read-prohibited (Chặn S3 mở công khai)
│   ├── required-tags (Bắt buộc gắn thẻ chi phí)
│   └── encrypted-volumes (Bắt buộc mã hóa ổ đĩa EBS)
└── Custom Rules: Do người dùng tự viết logic đánh giá bằng hàm AWS Lambda.

TỰ ĐỘNG KHẮC PHỤC (AUTO-REMEDIATION):
└── Khi Config đánh giá tài nguyên là "Non-Compliant" (Không tuân thủ)
    → Tự động kích hoạt AWS Systems Manager Automation Document để sửa lỗi 
      (Ví dụ: Tự động bật mã hóa S3 hoặc tự động đóng cổng Security Group).
```

---

## 💡 Các Tình Huống Kinh Điển Trong Đề Thi (Common Scenarios)

### Tình huống 1: Giám sát mức độ sử dụng RAM của máy ảo EC2
**Câu hỏi**: CloudWatch không hiển thị phần trăm sử dụng bộ nhớ RAM của EC2 instance. Làm thế nào để thu thập chỉ số này?  
**✅ ĐÁP ÁN ĐÚNG**: Cài đặt **CloudWatch Unified Agent** lên hệ điều hành EC2 để đẩy Memory Metrics lên CloudWatch dưới dạng Custom Metrics.

### Tình huống 2: Điều tra ai đã thực hiện lệnh xóa một file trong S3 bucket
**Câu hỏi**: Một tài liệu mật trên S3 bị xóa vào ban đêm. Cần xác định chính xác danh tính người thực hiện hành vi xóa file.  
**✅ ĐÁP ÁN ĐÚNG**: Bật **AWS CloudTrail với tùy chọn S3 Data Events** (thao tác `DeleteObject`).

### Tình huống 3: Tự động co giãn (Auto Scaling) dựa trên chỉ số tùy biến
**Câu hỏi**: Cần mở rộng số lượng worker EC2 dựa trên số lượng tác vụ đang chờ xử lý trong hàng đợi ứng dụng nội bộ.  
**✅ ĐÁP ÁN ĐÚNG**: Đẩy chỉ số độ sâu hàng đợi lên CloudWatch dưới dạng **Custom Metric** $\rightarrow$ Tạo **CloudWatch Alarm** $\rightarrow$ Kích hoạt chính sách **EC2 Auto Scaling**.

### Tình huống 4: Cảnh báo ngay khi CPU của EC2 vượt quá 80% trong 5 phút
**Câu hỏi**: Cần gửi email cảnh báo cho đội kỹ thuật khi máy chủ bị nghẽn CPU.  
**✅ ĐÁP ÁN ĐÚNG**: Tạo một **CloudWatch Alarm** trên chỉ số `CPUUtilization` với ngưỡng `> 80%` $\rightarrow$ Gán Action gửi thông báo tới một **Amazon SNS Topic** (đã đăng ký nhận email).

### Tình huống 5: Xác định nguyên nhân ứng dụng Microservices bị phản hồi chậm
**Câu hỏi**: Một hệ thống microservices phức tạp có thời gian phản hồi người dùng rất chậm, nhưng không rõ lỗi nằm ở service nào hay truy vấn database nào.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **AWS X-Ray** để truy vết phân tán (Distributed Tracing) và kiểm tra Service Map.

### Tình huống 6: Đảm bảo toàn bộ S3 bucket trong công ty luôn được mã hóa
**Câu hỏi**: Đội an ninh yêu cầu liên tục kiểm tra và cảnh báo nếu có bất kỳ S3 bucket nào chưa được bật tính năng mã hóa.  
**✅ ĐÁP ÁN ĐÚNG**: Kích hoạt **AWS Config** với Managed Rule `s3-bucket-server-side-encryption-enabled`.

### Tình huống 7: Truy cập Shell an toàn vào EC2 mà không cần mở cổng SSH
**Câu hỏi**: Quản trị viên cần đăng nhập dòng lệnh vào máy chủ EC2 đặt trong Private Subnet mà không muốn mở cổng 22, không cần Public IP và không muốn quản lý SSH Key Pairs.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **AWS Systems Manager Session Manager**.

---

## 🎓 Kiến Thức Bổ Sung Tốc Hành

### Các Thành Phần Của AWS Systems Manager (SSM)
```
SESSION MANAGER:
└── Đăng nhập Shell vào EC2 trực tiếp qua trình duyệt/CLI mà không cần mở cổng 22.

RUN COMMAND:
└── Thực thi lệnh/script đồng loạt trên hàng trăm máy chủ một cách an toàn.

PATCH MANAGER:
└── Tự động hóa việc quét và cập nhật các bản vá lỗi hệ điều hành (OS Patching).

PARAMETER STORE:
└── Lưu trữ cấu hình ứng dụng và mật khẩu (Hỗ trợ SecureString mã hóa KMS miễn phí).

AUTOMATION:
└── Thực thi các kịch bản Runbook tự động để bảo trì hoặc sửa chữa tài nguyên.
```

### So Sánh AWS Health Dashboards
- **AWS Health Dashboard (Cá nhân hóa)**: Hiển thị các sự cố hạ tầng và lịch bảo trì có **ảnh hưởng trực tiếp tới các tài nguyên trong chính tài khoản của bạn**.
- **Service Health Dashboard (Công khai toàn cầu)**: Hiển thị trạng thái hoạt động chung của toàn bộ các dịch vụ AWS trên toàn thế giới cho cộng đồng.

---

## 🚀 Ôn Tập Nhanh Trong 5 Phút (Quick Review)

### Cây Quyết Định Lựa Chọn Dịch Vụ Giám Sát
```
1. Bạn cần giải quyết vấn đề gì?
   - Theo dõi hiệu năng, đo tải, cảnh báo ngưỡng → Chọn Amazon CloudWatch.
   - Điều tra ai gọi API nào, vào thời điểm nào → Chọn AWS CloudTrail.
   - Kiểm tra tuân thủ cấu hình và tự động sửa sai → Chọn AWS Config.
   - Phân tích điểm nghẽn độ trễ microservices → Chọn AWS X-Ray.
   - Tư vấn tối ưu chi phí và thực hành tốt nhất → Chọn AWS Trusted Advisor.
   - Quản trị máy chủ, SSH không cần mở port 22 → Chọn AWS Systems Manager.

2. Đối với CloudWatch:
   - Cần theo dõi RAM hoặc dung lượng ổ đĩa → Bắt buộc cài CloudWatch Unified Agent.
   - Cần tần suất đo 1 phút thay vì 5 phút → Bật Detailed Monitoring.
   - Cần trích xuất số lượng lỗi từ log file → Dùng Metric Filters.
```

---

## 🎯 Kiểm Tra Nhanh Trước Khi Làm Đề

1. CloudWatch có tự động theo dõi bộ nhớ RAM của EC2 không? ➜ **Không (Bắt buộc phải cài CloudWatch Agent)**
2. Dịch vụ nào ghi lại toàn bộ lịch sử các cuộc gọi API? ➜ **AWS CloudTrail**
3. Lịch sử Event History của CloudTrail được tra cứu miễn phí trong bao lâu? ➜ **90 ngày**
4. Dịch vụ nào liên tục kiểm tra tài nguyên có tuân thủ cấu hình không? ➜ **AWS Config**
5. Dịch vụ nào hỗ trợ Distributed Tracing và Service Map cho microservices? ➜ **AWS X-Ray**
6. Thời gian lưu trữ mặc định của CloudWatch Logs là bao lâu? ➜ **Không bao giờ hết hạn (Never expire)**
7. CloudTrail có tự động ghi nhận các sự kiện dữ liệu S3 GetObject không? ➜ **Không (Data Events mặc định tắt vì có tính phí)**
8. Chu kỳ thu thập chỉ số mặc định của EC2 trên CloudWatch là mấy phút? ➜ **5 phút**
