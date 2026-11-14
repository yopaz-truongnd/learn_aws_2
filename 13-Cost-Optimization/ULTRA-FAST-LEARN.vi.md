# 13: Tối Ưu Hóa Chi Phí (Cost Optimization) - Tóm Tắt Siêu Tốc 🚀

## Các Khái Niệm Cơ Bản Về Định Giá AWS

### Mô Hình Dùng Bao Nhiêu Trả Bấy Nhiêu (Pay-As-You-Go)
- **Không chi phí trả trước (No upfront costs)**: Bật/tắt tài nguyên bất kỳ lúc nào.
- **Thanh toán theo mức sử dụng**: Tính theo từng giây, từng giờ hoặc từng GB lưu trữ.
- **Không phí chấm dứt (No termination fees)**: Xóa tài nguyên bất kỳ lúc nào mà không bị phạt.

### Ba Chiều Định Giá Cốt Lõi
1. **Điện toán (Compute)**: Tính theo giây/giờ (EC2, Lambda, Fargate).
2. **Lưu trữ (Storage)**: Tính theo GB lưu trữ mỗi tháng (S3, EBS, EFS).
3. **Truyền dữ liệu (Data Transfer)**:
   - **Dữ liệu vào (IN)**: Miễn phí (hầu hết mọi trường hợp).
   - **Dữ liệu ra (OUT - Internet)**: Có tính phí theo GB.
   - **Cùng một Region**: Thường miễn phí (qua private IP/AZ).
   - **Xuyên Region (Cross-region)**: Có tính phí.

---

## AWS Free Tier (Gói Miễn Phí)

### 3 Loại Gói Miễn Phí:

**1. Luôn Miễn Phí (Always Free)**
- **AWS Lambda**: 1 triệu lượt gọi (requests) và 3,2 triệu giây tính toán mỗi tháng.
- **Amazon DynamoDB**: 25 GB dung lượng lưu trữ, 25 RCU / 25 WCU.
- **Amazon SNS**: 1 triệu lượt publish mỗi tháng.
- **Amazon CloudWatch**: 10 metrics tùy biến, 10 alarms.
- **Amazon Cognito**: 50.000 người dùng hoạt động hàng tháng (MAU).

**2. Miễn Phí 12 Tháng Đầu (Dành cho tài khoản mới)**
- **Amazon EC2**: 750 giờ/tháng phiên bản t2.micro hoặc t3.micro (Linux/Windows).
- **Amazon S3**: 5 GB dung lượng lưu trữ Standard, 20.000 GET, 2.000 PUT.
- **Amazon RDS**: 750 giờ/tháng phiên bản db.t2.micro / db.t3.micro Single-AZ.
- **Amazon EBS**: 30 GB dung lượng ổ đĩa gp2/gp3.

**3. Dùng Thử Ngắn Hạn (Trials)**
- **Amazon Inspector**: Dùng thử 90 ngày.
- **Amazon QuickSight**: Dùng thử 30 ngày cho tác giả.
- **Amazon Lightsail**: 1 tháng dùng thử miễn phí.

---

## Tối Ưu Hóa Chi Phí EC2

### So Sánh Các Mô Hình Mua EC2
| Mô Hình | Mức Giảm Giá | Thời Hạn Cam Kết | Trường Hợp Sử Dụng Phù Hợp |
| :--- | :--- | :--- | :--- |
| **On-Demand** | 0% | Không có | Ứng dụng ngắn hạn, tải đột biến chưa dự đoán được |
| **Savings Plans** | Lên tới 72% | Cam kết 1 hoặc 3 năm ($/giờ) | Tải điện toán ổn định, linh hoạt thay đổi loại máy/Region |
| **Reserved Instances (RI)** | Lên tới 72% | Cam kết 1 hoặc 3 năm | Tải cơ sở (Steady-state), cấu hình cố định |
| **Spot Instances** | Lên tới 90% | Không có | Xử lý theo lô (batch), big data, ứng dụng chịu lỗi |
| **Dedicated Hosts** | 0% | Không có | Ràng buộc giấy phép phần mềm (BYOL), tuân thủ bảo mật |

### AWS Savings Plans
- **Compute Savings Plans**: Linh hoạt nhất (áp dụng tự động cho EC2, Fargate và Lambda bất kể OS, Region hay họ máy) - chiết khấu tới **66%**.
- **EC2 Instance Savings Plans**: Áp dụng cho một họ máy cụ thể trong một Region xác định - chiết khấu tới **72%**.
- **Kỳ hạn**: 1 năm hoặc 3 năm.
- **Tùy chọn thanh toán**: Trả trước toàn bộ (All Upfront - rẻ nhất), Trả trước một phần (Partial Upfront), Không trả trước (No Upfront).

### Reserved Instances (Phiên Bản Bảo Lưu)
- **Standard RI**: Chiết khấu cao nhất (tới 72%), không thể đổi họ máy (instance family).
- **Convertible RI**: Chiết khấu lên tới 66%, cho phép chuyển đổi họ máy, hệ điều hành.
- **Scheduled RI**: Dành cho tải chạy định kỳ theo lịch cố định hàng tuần/tháng.
- **RI Marketplace**: Có thể bán lại các gói Reserved Instances chưa dùng hết.

### Spot Instances
- **Tiết kiệm lên tới 90%** so với giá On-Demand.
- AWS sẽ phát cảnh báo trước **2 phút (2-minute warning)** trước khi thu hồi phiên bản.
- **Phù hợp nhất**: Tác vụ phân tích Big Data (EMR), xử lý hình ảnh, hàng đợi xử lý nền, CI/CD runners.
- **Spot Fleet**: Kết hợp linh hoạt giữa Spot Instances và On-Demand Instances để duy trì năng lực tính toán mục tiêu.

### Định Cỡ Chuẩn Xác (Right-Sizing)
- Lựa chọn đúng loại máy và kích thước phù hợp nhất với tải công việc.
- Dùng chỉ số CloudWatch (CPU, RAM utilization) để tìm máy cấu hình thừa thãi.
- **AWS Compute Optimizer**: Dùng Machine Learning đưa ra khuyến nghị tăng/giảm kích thước instance tối ưu.

---

## Tối Ưu Hóa Chi Phí Lưu Trữ

### Các Lớp Lưu Trữ S3 (Sắp xếp từ Rẻ Nhất → Đắt Nhất)
1. **S3 Glacier Deep Archive**: ~$1 / TB / tháng (Lưu trữ lưu trữ dài hạn 7-10 năm, lấy sau 12-48h).
2. **S3 Glacier Flexible Retrieval**: ~$4 / TB / tháng (Lấy dữ liệu từ vài phút đến vài giờ).
3. **S3 Glacier Instant Retrieval**: ~$4 / TB / tháng (Lấy dữ liệu trong mili-giây, phí truy xuất cao hơn).
4. **S3 One Zone-IA**: ~$10 / TB / tháng (Lưu 1 AZ, dữ liệu có thể tạo lại được).
5. **S3 Standard-IA**: ~$12.5 / TB / tháng (Dữ liệu ít truy cập nhưng cần lấy ngay, đa AZ).
6. **S3 Intelligent-Tiering**: Tự động chuyển tầng giữa Frequent, Infrequent, Archive khi không rõ mô hình truy cập.
7. **S3 Standard**: ~$23 / TB / tháng (Dữ liệu truy cập thường xuyên).

**Chiến lược tối ưu S3**:
- Cấu hình **S3 Lifecycle Rules** để tự động hạ tầng lưu trữ sau 30/90/180 ngày và xóa tệp cũ.
- Dùng **S3 Intelligent-Tiering** cho dữ liệu có tần suất truy cập không thể dự đoán trước.

### Tối Ưu Hóa Ổ Đĩa Amazon EBS
- Chuyển đổi từ **gp2 sang gp3**: Tiết kiệm ngay **20% chi phí**, hiệu năng cơ sở 3.000 IOPS và 125 MB/s miễn phí.
- **Xóa ổ đĩa EBS không còn gắn (Unattached volumes)** để tránh bị tính tiền oan.
- Xóa các bản **EBS Snapshots** cũ không còn cần thiết.
- Dùng loại ổ đĩa Cold HDD (`sc1`) cho dữ liệu ít truy cập cần dung lượng lớn giá rẻ.

---

## Tối Ưu Hóa Chi Phí Cơ Sở Dữ Liệu

### Amazon RDS
- Mua **RDS Reserved Instances** giúp tiết kiệm lên tới 69%.
- **Dừng máy chủ (Stop instances)** đối với các môi trường Dev/Test vào ban đêm và cuối tuần.
- Dùng **Aurora Serverless** cho các ứng dụng có tần suất sử dụng ngắt quãng (chỉ trả tiền khi có truy vấn).
- Dùng **Read Replicas** để san sẻ tải đọc thay vì phải nâng cấp instance chính lên cỡ đắt tiền.

### Amazon DynamoDB
- **On-Demand Mode**: Phù hợp khi lưu lượng truy cập thất thường, khó lường trước.
- **Provisioned Mode**: Rẻ hơn khi tải đã ổn định và có thể dự báo được (kết hợp Auto Scaling).
- Mua **DynamoDB Reserved Capacity** giúp tiết kiệm tới 76%.
- Bật tính năng **TTL (Time to Live)** miễn phí để tự động xóa các bản ghi hết hạn, giảm chi phí lưu trữ.

---

## Tối Ưu Hóa Chi Phí Truyền Dữ Liệu (Data Transfer)

- **Cùng một Region**: Miễn phí hoặc chi phí cực thấp khi truyền nội bộ trong cùng AZ hoặc qua VPC Peering.
- **Sử dụng CloudFront**: Truyền dữ liệu từ S3 ra Internet đắt hơn ($0.09/GB) so với truyền qua CloudFront ($0.085/GB), hơn nữa truyền từ S3 sang CloudFront là **hoàn toàn MIỄN PHÍ** ($0.00/GB).
- **Sử dụng VPC Endpoints (Gateway / Interface)**: Truy cập S3/DynamoDB trực tiếp trong mạng AWS, tránh cước phí đắt đỏ của NAT Gateway hoặc Internet Gateway.
- **AWS Direct Connect**: Tiết kiệm chi phí truyền dữ liệu ra Internet khi có lưu lượng truyền tải on-premises cực lớn.

---

## Các Công Cụ Quản Lý Chi Phí của AWS

### AWS Cost Explorer
- Giao diện trực quan hóa dữ liệu chi phí và mức sử dụng trong quá khứ và hiện tại.
- Phân tích theo dịch vụ, tài khoản, Availability Zone hoặc Tag.
- Dự báo chi phí (Forecast) cho tối đa 12 tháng tiếp theo.
- Đưa ra đề xuất mua Reserved Instances và Savings Plans tối ưu.

### AWS Budgets
- Thiết lập ngân sách tùy chỉnh (chi phí tiền tệ, mức sử dụng tài nguyên, tỷ lệ khai thác RI/Savings Plans).
- Gửi cảnh báo tự động qua **Amazon SNS hoặc Email** khi chi phí thực tế hoặc dự báo vượt ngưỡng (ví dụ: chạm 80% ngân sách).
- **Miễn phí 2 ngân sách đầu tiên**, mỗi ngân sách tiếp theo chỉ tốn $0.02/ngày.

### AWS Cost and Usage Report (CUR)
- Báo cáo chi tiết và toàn diện nhất về dữ liệu hóa đơn của AWS.
- Phân tích chi tiết theo từng giờ, từng ngày và từng tài nguyên cụ thể.
- Xuất file vào Amazon S3, cho phép truy vấn trực tiếp bằng **Amazon Athena** và vẽ biểu đồ qua **Amazon QuickSight**.

### Thẻ Phân Bổ Chi Phí (Cost Allocation Tags)
- Gắn nhãn (tags) tài nguyên theo dự án, trung tâm chi phí (cost center), phòng ban hoặc môi trường (dev/staging/prod).
- Gồm có: User-Defined Tags (người dùng tự định nghĩa) và AWS-Generated Tags (hệ thống tự tạo như `aws:createdBy`).
- Bắt buộc phải **Kích hoạt thẻ (Activate)** trong bảng điều khiển AWS Billing thì mới xuất hiện trong báo cáo chi phí.

### AWS Compute Optimizer
- Sử dụng thuật toán Machine Learning phân tích lịch sử sử dụng để đưa ra khuyến nghị điều chỉnh cấu hình (Right-sizing).
- Áp dụng cho: EC2 instances, Auto Scaling Groups, EBS volumes và Lambda functions.
- Hoàn toàn **Miễn Phí** sử dụng.

### AWS Trusted Advisor
- Kiểm tra toàn diện tài nguyên theo 5 danh mục: Tối ưu chi phí, Hiệu năng, Bảo mật, Chịu lỗi và Giới hạn dịch vụ.
- Hạng mục tối ưu chi phí giúp phát hiện: RDS idle, Elastic IP không gán, EC2 thiếu tải, ổ đĩa EBS mồ côi.
- Các kiểm tra chi phí chuyên sâu yêu cầu gói hỗ trợ **Business hoặc Enterprise Support**.

---

## Hóa Đơn Hợp Nhất (Consolidated Billing)

- Tính năng của **AWS Organizations** cho phép gộp hóa đơn của nhiều tài khoản thành viên về một tài khoản thanh toán duy nhất (Management Account).
- **Hưởng chiết khấu theo khối lượng (Volume Discounts)**: Gộp tổng dung lượng lưu trữ S3 hoặc truyền dữ liệu của tất cả tài khoản để đạt các mốc giá rẻ hơn.
- **Chia sẻ quyền lợi Reserved Instances / Savings Plans**: Các tài khoản trong cùng tổ chức có thể dùng chung năng lực RI/SP chưa khai thác hết.
- Là tính năng hoàn toàn **MIỄN PHÍ**.

---

## Mẹo Nhớ Nhanh Cho Bài Thi SAA-C03
- **Savings Plans**: Linh hoạt nhất, giảm tới 72% cho EC2/Fargate/Lambda.
- **Spot Instances**: Giảm sâu nhất (tới 90%), dùng cho batch processing chịu lỗi.
- **S3 Lifecycle Rules**: Tự động chuyển dữ liệu sang IA/Glacier để tiết kiệm chi phí lưu trữ.
- **Chuyển gp2 sang gp3**: Tiết kiệm 20% chi phí EBS ngay lập tức với hiệu năng cao hơn.
- **Tắt máy Dev ngoài giờ**: Biện pháp tiết kiệm chi phí nhanh và hiệu quả nhất cho môi trường phát triển.
- **CloudFront + S3**: Luôn rẻ hơn việc cho người dùng tải trực tiếp từ S3 ra ngoài Internet.
- **VPC Endpoints**: Cắt giảm chi phí NAT Gateway khi EC2 giao tiếp với S3/DynamoDB.
- **AWS Budgets**: Dùng để đặt ngưỡng ngân sách và cảnh báo sớm.
- **Cost Explorer**: Dùng để phân tích trực quan hóa xu hướng chi tiêu và xem gợi ý mua RI/SP.
- **Consolidated Billing**: Gộp hóa đơn nhiều tài khoản trong AWS Organizations để hưởng chiết khấu dung lượng lớn.
