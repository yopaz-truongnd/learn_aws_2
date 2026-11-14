# ⚡ Học Nhanh - Tối Ưu Hóa Chi Phí (Cost Optimization)

> **Thời gian hoàn thành**: 40-50 phút | **Tỷ trọng đề thi**: ~10-15%

## 🎯 Khái Niệm Bắt Buộc Phải Nắm Vững (5 Phút)

### Bảng Chọn Nhanh Phương Án Tối Ưu Chi Phí
```
TẢI CHẠY LIÊN TỤC 24/7 CỐ ĐỊNH?  → Reserved Instances / Savings Plans
CẦN LINH HOẠT EC2 / Fargate / Lambda? → Compute Savings Plans
TÁC VỤ CHẤP NHẬN BỊ GIÁN ĐOẠN?   → Spot Instances (giảm tới 90%)
KHÔNG DỰ ĐOÁN ĐƯỢC / NGẮN HẠN?   → On-Demand
RÀNG BUỘC BẢN QUYỀN THEO SOCKET? → Dedicated Hosts
XEM BIỂU ĐỒ & DỰ BÁO CHI TIÊU?   → AWS Cost Explorer
ĐẶT NGƯỠNG & BẮN CẢNH BÁO?       → AWS Budgets
DỮ LIỆU HÓA ĐƠN CHI TIẾT TỪNG DÒNG? → Cost and Usage Report (CUR) + Athena
PHÂN BỔ CHI PHÍ THEO DỰ ÁN?      → Cost Allocation Tags (phải kích hoạt)
MỘT HÓA ĐƠN CHO NHIỀU ACCOUNT?   → Organizations Consolidated Billing
TÍNH TOÁN CHI PHÍ TRƯỚC KHI DỰNG? → AWS Pricing Calculator
KHUYẾN NGHỊ ĐỊNH CỠ TỰ ĐỘNG (ML)? → AWS Compute Optimizer
KIỂM TRA THỰC HÀNH TỐT NHẤT?     → AWS Trusted Advisor
```

**Mẹo ghi nhớ**: *"Explorer để soi quá khứ, Budgets để hãm tương lai, CUR chứa trọn từng dòng, Calculator tính tiền trước khi làm"*

### Tư Duy 7 Bước Tối Ưu Chi Phí
```
1. STOP    → Tắt hoặc xóa ngay các tài nguyên không dùng (thắng lợi nhanh và lớn nhất)
2. SHRINK  → Thu nhỏ quy mô (Right-size) sát với tải thực tế bằng Compute Optimizer
3. COMMIT  → Mua Reserved / Savings Plans cho phần tải nền cố định (Baseline)
4. BID     → Dùng Spot Instances cho các tác vụ chịu lỗi, xử lý lô
5. TIER    → Đẩy dữ liệu sang các lớp lưu trữ rẻ hơn (S3 Lifecycle)
6. SCALE   → Kết hợp Auto Scaling và Serverless: chỉ trả tiền cho cái thực dùng
7. WATCH   → Giám sát chặt chẽ bằng Tags, Budgets, Cost Explorer định kỳ
```

---

## 📊 Bảng Tham Chiếu Nhanh

### Các Lựa Chọn Mua Máy Chủ EC2
| Lựa Chọn | Mức Giảm Giá | Cam Kết | Phù Hợp Nhất Cho |
| :--- | :--- | :--- | :--- |
| **On-Demand** | 0% | Không | Ứng dụng ngắn hạn, lưu lượng không đoán trước, thử nghiệm |
| **Reserved Instances** | Lên tới 72% | 1 hoặc 3 năm | Tải cố định, dự đoán được trong thời gian dài |
| **Savings Plans** | Lên tới 72% | 1 hoặc 3 năm ($/giờ) | Tải ổn định nhưng cần tính linh hoạt cao về loại máy/Region |
| **Spot Instances** | Lên tới 90% | Không | Tác vụ chịu lỗi (Fault-tolerant), xử lý lô (Batch), Big Data |
| **Dedicated Hosts** | Tùy biến | Tùy chọn 1-3 năm | Tuân thủ bảo mật phần cứng, giấy phép phần mềm theo Core/Socket |
| **Dedicated Instances** | Đắt hơn shared | Không | Cách ly vật lý cấp phần cứng, không cần quyền kiểm soát máy chủ vật lý |
| **Capacity Reservation** | 0% (Tính giá On-Demand) | Không | Đảm bảo giữ chỗ công suất máy chủ trong một AZ nhất định |

---

### So Sánh: Savings Plans vs Reserved Instances
| Đặc Điểm | Savings Plans | Reserved Instances (RI) |
| :--- | :--- | :--- |
| **Hình thức cam kết** | Cam kết số tiền chi tiêu ($/giờ) | Cam kết cấu hình instance cụ thể |
| **Độ linh hoạt** | Rất cao | Thấp hơn |
| **Phạm vi áp dụng** | Tự động bao phủ EC2, Fargate, Lambda | Áp dụng cho EC2 (RDS, Redshift có gói RI riêng) |
| **Điều chỉnh thay đổi** | Tự động áp dụng khi cấu hình thay đổi | Phải đổi (Convertible) hoặc bán trên Marketplace |
| **Mức chiết khấu tối đa** | Lên tới 72% | Lên tới 72% |

---

### Bảng So Sánh Các Công Cụ Quản Lý Chi Phí
| Công Cụ | Mục Đích Chính | Tính Năng Nổi Bật |
| :--- | :--- | :--- |
| **Cost Explorer** | Trực quan hóa & phân tích chi tiêu | Vẽ biểu đồ, dự báo xu hướng, gợi ý mua RI/Savings Plans |
| **AWS Budgets** | Đặt giới hạn ngân sách & cảnh báo | Cảnh báo chi phí thực tế & dự báo, kích hoạt Budget Actions |
| **Cost & Usage Report (CUR)** | Dữ liệu hóa đơn chi tiết nhất | Xuất từng dòng ra S3, dùng Amazon Athena để truy vấn SQL |
| **Cost Allocation Tags** | Phân bổ chi phí theo dự án/team | Bắt buộc phải kích hoạt (Activate) trong Billing console |
| **Pricing Calculator** | Ước tính chi phí trước khi xây dựng | Xuất báo cáo PDF/CSV, chia sẻ đường link cấu hình giá |
| **Compute Optimizer** | Tự động đề xuất cấu hình (Right-sizing) | Dùng ML phân tích EC2, EBS, Lambda, Auto Scaling |
| **Trusted Advisor** | Rà soát thực hành kiến trúc tốt nhất | Kiểm tra idle RDS, unattached EBS (cần Business/Enterprise) |
| **Consolidated Billing** | Gộp hóa đơn cho nhiều tài khoản AWS | Hưởng chiết khấu bậc thang theo khối lượng, dùng chung RI/SP |

---

### Bảng Giá Các Lớp Lưu Trữ S3 (Từ Rẻ Nhất Đến Đắt Nhất)
| Lớp Lưu Trữ | Giá $/GB/tháng | Thời Gian Lấy Dữ Liệu | Trường Hợp Sử Dụng Phù Hợp |
| :--- | :--- | :--- | :--- |
| **Glacier Deep Archive** | ~$0.00099 | 12 - 48 giờ | Lưu trữ hồ sơ lâu năm (7-10 năm), rất hiếm khi đọc |
| **Glacier Flexible Retrieval** | ~$0.0036 | Vài phút đến vài giờ | Sao lưu định kỳ, chấp nhận chờ vài giờ để phục hồi |
| **Glacier Instant Retrieval** | ~$0.004 | Vài mili-giây | Dữ liệu lưu trữ lâu nhưng khi cần là phải có ngay lập tức |
| **One Zone-IA** | ~$0.01 | Tức thì (mili-giây) | Lưu ở 1 AZ duy nhất, dữ liệu ít đọc và có thể tạo lại được |
| **Standard-IA** | ~$0.0125 | Tức thì (mili-giây) | Dữ liệu ít truy cập nhưng cần độ bền đa AZ |
| **S3 Standard** | ~$0.023 | Tức thì (mili-giây) | Dữ liệu thường xuyên truy cập hàng ngày |
| **S3 Intelligent-Tiering** | $0.023 + phí monitor | Tức thì | Dữ liệu không rõ tần suất hoặc có mô hình truy cập biến động |

---

## 🔥 Các Chủ Đề Nóng Trong Kỳ Thi

### 1. Reserved Instances (Phiên Bản Bảo Lưu)
- Cam kết thời hạn **1 năm hoặc 3 năm** để nhận chiết khấu lên đến 72%.
- **Các hình thức thanh toán**:
  - **All Upfront**: Trả hết 100% trước → Nhận mức giảm giá cao nhất.
  - **Partial Upfront**: Trả trước một phần → Mức giảm giá trung bình.
  - **No Upfront**: Không trả trước, trả góp đều hàng tháng → Mức giảm giá thấp nhất.
- **Phân loại**:
  - **Standard RI**: Chiết khấu cao nhất (tới 72%), không đổi được họ máy, **có thể bán lại trên RI Marketplace**.
  - **Convertible RI**: Chiết khấu tối đa 66%, cho phép linh hoạt đổi họ máy, OS, tenancy, nhưng **không thể bán** trên Marketplace.
- **Phạm vi (Scope)**:
  - **Regional RI**: Áp dụng cho mọi AZ trong Region, tự động chia tách theo cỡ máy (size flexibility), nhưng **không giữ chỗ công suất**.
  - **Zonal RI**: Cố định vào một AZ cụ thể, **đảm bảo giữ chỗ công suất (Capacity Reservation)**, không có size flexibility.

---

### 2. AWS Savings Plans
- Cam kết mức chi tiêu cố định tính bằng **$/giờ** trong vòng 1 hoặc 3 năm.
- **Compute Savings Plans**: Linh hoạt nhất (giảm tới 66%). Tự động áp dụng cho EC2 (bất kể họ máy, kích thước, OS, Region), AWS Fargate và AWS Lambda.
- **EC2 Instance Savings Plans**: Giảm tới 72%. Cố định vào một họ máy cụ thể trong một Region (cho phép linh hoạt kích cỡ instance, hệ điều hành).
- Mức sử dụng vượt quá cam kết sẽ được tính theo giá On-Demand thông thường.

**Mẹo thi**: Cụm từ *"Chạy trên nhiều Region khác nhau / kết hợp EC2, Fargate và Lambda"* = Chọn ngay **Compute Savings Plans**.

---

### 3. Spot Instances
- Tiết kiệm lên tới **90%** so với On-Demand.
- AWS có thể thu hồi bất kỳ lúc nào khi cần thêm công suất, với cảnh báo trước **2 phút (2-minute warning)** thông qua Instance Metadata và EventBridge.
- **Phù hợp**: Tác vụ phân tích dữ liệu EMR, xử lý ảnh/video theo lô, CI/CD runners, tầng web stateless nằm sau bộ cân bằng tải.
- **Tuyệt đối không dùng cho**: Cơ sở dữ liệu sản xuất (RDS), ứng dụng xử lý giao dịch đơn lẻ không có khả năng resume.

---

### 4. Dedicated Hosts vs Dedicated Instances vs Capacity Reservations
- **Dedicated Host**: Toàn bộ máy chủ vật lý dành riêng cho bạn. Cho phép xem số socket/core vật lý, kiểm soát vị trí đặt máy chủ. Bắt buộc dùng cho mô hình mang bản quyền riêng (**BYOL** - Bring Your Own License) tính theo core/socket.
- **Dedicated Instance**: Đảm bảo máy chủ ảo của bạn không chạy chung phần cứng vật lý với khách hàng khác. Tính giá theo từng instance, rẻ hơn Dedicated Host.
- **Capacity Reservation**: Đảm bảo AWS luôn giữ chỗ sẵn tài nguyên trong 1 AZ cụ thể. Tính phí theo giá On-Demand liên tục kể cả khi bạn không bật máy chủ chạy trên đó.

---

### 5. AWS Budgets & Budget Actions
- **4 Loại Ngân Sách**: Cost (chi phí tiền), Usage (số giờ/GB/request sử dụng), Savings Plans (tỷ lệ bao phủ), Reservation (tỷ lệ khai thác RI).
- **Cơ chế cảnh báo (Alerts)**:
  - Cảnh báo thực tế (Actual): Khi chi phí thực tế vượt ngưỡng (ví dụ: chạm 80%).
  - Cảnh báo dự báo (Forecasted): Khi thuật toán dự báo chi phí cuối tháng sẽ vượt ngưỡng.
- **Hành động tự động (Budget Actions)**:
  - Gắn chính sách IAM hạn chế quyền (ví dụ: cấm khởi tạo thêm EC2).
  - Tự động dừng (Stop) các instance EC2 hoặc RDS.

---

### 6. Thẻ Phân Bổ Chi Phí (Cost Allocation Tags)
- Cho phép gắn nhãn tài nguyên để theo dõi chi tiêu theo từng dự án, phòng ban hoặc môi trường (Dev/Staging/Prod).
- **Quy tắc thi bắt buộc phải nhớ**: Sau khi gắn tag lên tài nguyên, bạn **PHẢI VÀO BILLING CONSOLE ĐỂ KÍCH HOẠT (ACTIVATE)** thẻ đó thì nó mới hiển thị trong Cost Explorer và báo cáo CUR. Thẻ không có giá trị hồi tố (chỉ áp dụng cho chi phí phát sinh sau thời điểm kích hoạt).

---

### 7. Tối Ưu Chi Phí Truyền Dữ Liệu (Data Transfer)
- **Miễn phí**: Dữ liệu nạp từ Internet vào AWS (Data IN), truyền dữ liệu từ S3 sang CloudFront.
- **Tính phí**: Dữ liệu truyền từ AWS ra ngoài Internet (Data OUT).
- **Biện pháp giảm cước**:
  - Đặt CloudFront phía trước S3: Cước Data OUT của CloudFront rẻ hơn S3 trực tiếp, đồng thời giảm số lượt tải về origin.
  - Sử dụng **VPC Gateway Endpoints** cho S3 và DynamoDB để tránh phải truyền qua NAT Gateway (tiết kiệm phí xử lý dữ liệu của NAT Gateway $0.045/GB).
  - Giữ các tài nguyên giao tiếp thường xuyên trong cùng một AZ/Region.

---

## 💡 Các Kịch Bản Đề Thi Thường Gặp

| Kịch Bản Đề Bài | Đáp Án Tối Ưu |
| :--- | :--- |
| Máy chủ cơ sở dữ liệu production chạy liên tục 24/7 trong 3 năm | **Reserved Instances hoặc Savings Plans 3 năm** |
| Ứng dụng kết hợp EC2, Fargate, Lambda trên nhiều Region, cần linh hoạt | **Compute Savings Plans** |
| Xử lý dữ liệu hàng đêm theo lô, có thể chạy lại nếu gặp sự cố | **Spot Instances** |
| Môi trường Dev/Test chỉ sử dụng vào giờ hành chính thứ 2 - thứ 6 | **Tự động Stop máy chủ ngoài giờ (Instance Scheduler)** |
| Theo dõi chi tiêu chi tiết theo từng phòng ban/dự án | **Cost Allocation Tags (kích hoạt trong Billing Console)** |
| Cảnh báo cho quản lý khi chi phí dự kiến tháng này vượt 10.000$ | **AWS Budgets (Forecasted cost alert)** |
| Tự động ngăn chặn lập trình viên tạo thêm EC2 khi hết ngân sách | **AWS Budget Actions (gắn IAM Policy / SCP)** |
| Tìm kiếm các EC2 instance đang bị thừa thãi cấu hình (over-provisioned) | **AWS Compute Optimizer** |
| Cần phân tích chuyên sâu dữ liệu thanh toán từng dòng bằng truy vấn SQL | **Cost and Usage Report (CUR) + Amazon Athena** |
| Lưu giữ log cũ lâu năm với chi phí rẻ nhất, chấp nhận lấy sau 12-48h | **S3 Lifecycle chuyển sang S3 Glacier Deep Archive** |
| Dữ liệu S3 có mô hình truy cập biến động, không đoán trước được | **S3 Intelligent-Tiering** |
| Gộp chiết khấu theo dung lượng cho nhiều tài khoản của công ty | **AWS Organizations Consolidated Billing** |
| Tính toán ước lượng chi phí của hệ thống mới trước khi triển khai | **AWS Pricing Calculator** |
| Chạy phần mềm Microsoft/Oracle yêu cầu bản quyền tính theo Socket/Core | **EC2 Dedicated Hosts** |
| Giảm chi phí kết nối từ EC2 trong Private Subnet tới S3 | **Gateway VPC Endpoint cho S3** (thay thế NAT Gateway) |

---

## 🚀 Ôn Tập Nhanh 5 Phút Cuối

### Những Sai Lầm Phổ Biến Cần Tuyệt Đối Tránh
❌ Mua cam kết 3 năm cho các dự án ngắn hạn hoặc chưa ổn định kiến trúc.  
❌ Dùng Spot Instances cho cơ sở dữ liệu hoặc các tác vụ không thể restart.  
❌ Quên kích hoạt Cost Allocation Tags trong Billing console.  
❌ Nghĩ rằng gắn Tag sẽ tự động phân loại được chi phí của các tháng trước (Tags không có giá trị hồi tố).  
❌ Nhầm lẫn giữa AWS Budgets (chủ động cảnh báo, chặn vượt ngưỡng) và Cost Explorer (phân tích, xem biểu đồ quá khứ).  
❌ Mua EC2 Instance Savings Plans khi ứng dụng cần linh hoạt chuyển đổi giữa nhiều Region.  
❌ Bỏ quên các ổ đĩa EBS không gắn (unattached) và các địa chỉ Elastic IP nhàn rỗi (Elastic IP không gán vào máy chạy vẫn bị tính tiền).  
❌ Dùng NAT Gateway để truyền hàng terabyte dữ liệu vào S3 thay vì mở VPC Endpoint miễn phí.
