# ⚡ Học Nhanh - Dịch Vụ Điện Toán (Compute Services)

> **Thời gian hoàn thành**: 60–90 phút | **Tỷ trọng đề thi**: ~20–25% (Trọng tâm lớn nhất của đề thi SAA-C03)

---

## 🎯 Bảng chọn nhanh dịch vụ tính toán (5 phút)

```
CẦN MÁY ẢO TOÀN QUYỀN OS? ──────────► Amazon EC2
CẦN CHẠY CODE SERVERLESS KHÔNG MÁY CHỦ? ► AWS Lambda
CẦN CHẠY DOCKER CONTAINER? ─────────► ECS / EKS / AWS Fargate
CẦN NỀN TẢNG PAAS UPLOAD CODE LÀ CHẠY? ─► AWS Elastic Beanstalk
CẦN TỰ ĐỘNG TĂNG/GIẢM THEO TẢI? ─────► Auto Scaling Group (ASG)
CẦN CÂN BẰNG TẢI LƯỢNG TRUY CẬP? ────► Elastic Load Balancing (ALB / NLB / GWLB)
```

---

## 📊 Bảng tra cứu các dòng máy ảo EC2

| Dòng | Tên viết tắt | Đặc điểm kỹ thuật | Trường hợp sử dụng chuẩn trong đề thi |
|---|---|---|---|
| **C** | Compute | Tối ưu CPU, xung nhịp cao | Xử lý dữ liệu hàng loạt (Batch), mã hóa media, máy chủ game |
| **R** | RAM/Memory | Tối ưu dung lượng RAM | In-memory cache (Redis, Memcached), cơ sở dữ liệu quan hệ lớn |
| **M** | Medium/General | Cân bằng CPU, RAM, Network | Web servers, Backend APIs doanh nghiệp thông thường |
| **T** | Tiny/Burstable | Tiết kiệm chi phí, bùng nổ CPU Credits | Môi trường Dev/Test, website có lưu lượng truy cập thấp/ngắt quãng |
| **P / G** | GPU | Card đồ họa chuyên dụng | Machine Learning, Deep Learning, Render 3D đồ họa |
| **I / D** | I/O & Storage | Ổ cứng NVMe SSD tốc độ siêu cao | Cơ sở dữ liệu NoSQL, Apache Cassandra, Data Warehousing |

**Cú pháp đọc tên**: `t3.medium` = Dòng (t) + Thế hệ chip (3) + Kích cỡ phần cứng (medium).

---

## 💰 Các mô hình giá mua EC2 (Quy tắc OSRSD)

| Mô hình | Mức giảm giá | Cam kết thời gian | Đặc điểm cốt lõi trong đề thi | Có bị thu hồi gián đoạn không? |
|---|---|---|---|:---:|
| **On-Demand** | 0% (Giá niêm yết) | Không | Dùng ngắn hạn, lưu lượng khó đoán, giai đoạn phát triển ban đầu | ❌ Không |
| **Spot Instances** | Lên tới 90% | Không | Xử lý hàng loạt, Render, Batch job có thể chạy lại nếu bị ngắt | ⚠️ **CÓ** (Báo trước 2 phút) |
| **Reserved Instances (RI)** | Lên tới 72% | 1 hoặc 3 năm | Workload ổn định chạy liên tục 24/7 (Database, Core Backend) | ❌ Không |
| **Savings Plans** | Lên tới 66–72% | 1 hoặc 3 năm | Cam kết số tiền chi trả ($/giờ), áp dụng linh hoạt cho EC2, Fargate, Lambda | ❌ Không |
| **Dedicated Hosts** | Đắt nhất | 1 hoặc 3 năm | Kiểm soát toàn bộ phần cứng vật lý máy chủ (Dùng license riêng BYOL, tuân thủ y tế/tài chính) | ❌ Không |

---

## 🔥 Các chủ đề trọng tâm trong đề thi

### 1. Bảng chọn bộ cân bằng tải (Cực kỳ quan trọng!)
| Loại Load Balancer | Tầng mạng (OSI) | Giao thức hỗ trợ | Kịch bản đề thi điển hình | Tính năng sát thủ |
|---|---|---|---|---|
| **ALB (Application)** | Layer 7 | HTTP, HTTPS, gRPC, WebSocket | Ứng dụng Web, Microservices, Containers | Định tuyến theo URL Path (`/api`, `/users`), Hostname, Lambda target |
| **NLB (Network)** | Layer 4 | TCP, UDP, TLS | Hiệu năng cực đỉnh, độ trễ siêu thấp, game online | **Cung cấp IP tĩnh cố định**, xử lý hàng triệu request/giây |
| **GWLB (Gateway)** | Layer 3 | IP Packets | Triển khai thiết bị mạng an ninh bên thứ ba | GENEVE protocol, đưa traffic qua cụm Firewall ảo |

### 2. Các chiến lược chính sách Auto Scaling
```
1. TARGET TRACKING (Phổ biến & Đơn giản nhất - Khuyên dùng)
   └── "Luôn duy trì mức sử dụng CPU trung bình ở mức 50%"
   
2. STEP SCALING (Theo từng nấc cảnh báo)
   └── CPU từ 60% đến 70% ➜ Tăng thêm 1 instance
   └── CPU từ 70% đến 85% ➜ Tăng thêm 3 instances
   
3. SCHEDULED SCALING (Theo lịch hẹn giờ)
   └── "Thêm 10 máy ảo vào lúc 8h sáng thứ Hai để đón đầu giờ làm việc"
   
4. PREDICTIVE SCALING (Dự đoán bằng AI/ML)
   └── Tự động phân tích lịch sử tuần trước để tăng máy trước giờ cao điểm
```

### 3. Nhóm vị trí máy ảo (Placement Groups)
| Loại | Cách đặt máy ảo | Phạm vi AZ | Mục đích tối thượng |
|---|---|---|---|
| **Cluster** | Đặt chung trên 1 tủ Rack vật lý | **Duy nhất 1 AZ** | Độ trễ mạng cực thấp (10–100 Gbps), tính toán khoa học HPC |
| **Spread** | Đặt trên các tủ Rack nguồn độc lập | Đa AZ | Tối đa **7 instances / AZ**, ứng dụng tối quan trọng không được phép chết cùng lúc |
| **Partition** | Chia thành các nhóm phân vùng riêng biệt | Đa AZ | Các ứng dụng xử lý phân tán dữ liệu lớn (Hadoop, HDFS, Cassandra, Kafka) |

### 4. Thông số then chốt về AWS Lambda (Bắt buộc phải thuộc)
- **Thời gian chạy tối đa (Timeout)**: **15 phút** (Nếu tác vụ chạy lâu hơn 15 phút, bắt buộc phải chuyển sang ECS Fargate hoặc EC2/Batch).
- **Bộ nhớ RAM**: Tối đa 10 GB (10.240 MB).
- **Bộ nhớ tạm `/tmp`**: Từ 512 MB đến 10 GB.
- **Kích thước gói code**: 50 MB (nén zip), 250 MB (giải nén).
- **Concurrency mặc định**: 1.000 thực thi đồng thời.

---

## 💡 Các tình huống đề thi thực tế (Exam Scenarios)

### Tình huống 1: Tối ưu chi phí cho hệ thống chạy liên tục
- **Đề bài**: Hệ thống cơ sở dữ liệu chạy liên tục 24/7/365 với cấu hình không thay đổi trong 2 năm tới.
- ✅ **ĐÁP ÁN**: Chọn **Reserved Instances** (Cam kết 3 năm, trả trước toàn bộ hoặc một phần) để tiết kiệm tới 72%.

### Tình huống 2: Lưu lượng truy cập biến động đột biến
- **Đề bài**: Website bán vé xem ca nhạc thường xuyên có lượng truy cập tăng vọt đột ngột vào các khung giờ mở bán.
- ✅ **ĐÁP ÁN**: Sử dụng **Auto Scaling Group** kết hợp chính sách **Target Tracking** dựa trên số lượng request của ALB hoặc CPU utilization.

### Tình huống 3: Yêu cầu địa chỉ IP tĩnh cho đối tác cấu hình Firewall
- **Đề bài**: Khách hàng doanh nghiệp yêu cầu một địa chỉ IP tĩnh cố định (Static IP) để họ cấu hình whitelist trên tường lửa của họ trước khi kết nối vào ứng dụng.
- ✅ **ĐÁP ÁN**: Sử dụng **Network Load Balancer (NLB)** vì NLB cung cấp Elastic IP tĩnh cho mỗi Availability Zone (ALB không có IP tĩnh).

### Tình huống 4: Định tuyến vi dịch vụ Microservices
- **Đề bài**: Lưu lượng gửi tới đường dẫn `example.com/orders` cần vào cụm máy chủ Đơn hàng, còn `example.com/users` cần vào cụm máy chủ Người dùng.
- ✅ **ĐÁP ÁN**: Sử dụng **Application Load Balancer (ALB)** với tính năng **Path-based routing**.

### Tình huống 5: Tác vụ tính toán xử lý ảnh ngắn
- **Đề bài**: Khi người dùng tải ảnh lên S3, hệ thống cần tự động tạo ảnh thu nhỏ (thumbnail) trong vòng dưới 1 phút mà không cần duy trì máy chủ chạy ngầm.
- ✅ **ĐÁP ÁN**: Sử dụng **AWS Lambda** được kích hoạt tự động bởi sự kiện **S3 Event Notification (`s3:ObjectCreated:*`)**.

### Tình huống 6: Tiết kiệm tối đa cho việc xử lý video hàng loạt
- **Đề bài**: Công ty cần render 10.000 video quảng cáo qua đêm, tiến trình có thể tự động chạy lại nếu bị ngắt quãng giữa chừng, ưu tiên chi phí thấp nhất.
- ✅ **ĐÁP ÁN**: Sử dụng cụm máy ảo **Spot Instances** (giảm giá tới 90%).

---

## 🎓 Phân biệt Instance Store vs EBS

```
INSTANCE STORE (Lưu trữ tạm thời - Ephemeral Storage)
├── Ổ cứng vật lý gắn trực tiếp trong lòng máy chủ mẹ
├── Tốc độ IOPS cực cao, độ trễ cực thấp
├── MẤT TOÀN BỘ DỮ LIỆU khi máy ảo bị Stop hoặc Terminate
└── Sử dụng cho: Bộ nhớ đệm (Cache), dữ liệu tạm, bộ đệm swap

EBS VOLUME (Lưu trữ khối mạng - Network Attached Block Storage)
├── Ổ cứng kết nối qua mạng nội bộ của Data Center
├── Bền bỉ độc lập, dữ liệu VẪN CÒN NGUYÊN khi Stop máy ảo
├── Hỗ trợ chụp ảnh sao lưu tức thời (EBS Snapshots) lên S3
└── Sử dụng cho: Ổ đĩa cài hệ điều hành (Boot volume), Database
```

---

## 🎯 Bài tập phản xạ nhanh (Tự kiểm tra)

1. Thời gian chạy tối đa (timeout) của một hàm AWS Lambda là bao lâu? ➜ **Đáp án: 15 phút**
2. Bộ cân bằng tải nào phù hợp nhất cho kiến trúc Microservices và Container? ➜ **Đáp án: Application Load Balancer (ALB)**
3. Loại giá máy ảo nào rẻ nhất (giảm tới 90%) cho công việc chịu lỗi được? ➜ **Đáp án: Spot Instances**
4. Số lượng máy ảo tối đa trên mỗi AZ trong nhóm Spread Placement Group là bao nhiêu? ➜ **Đáp án: 7 instances / AZ**
5. Load Balancer nào hỗ trợ gắn địa chỉ IP tĩnh cố định (Elastic IP)? ➜ **Đáp án: Network Load Balancer (NLB)**
6. Thời gian chờ nguội (cooldown period) mặc định của Auto Scaling là bao lâu? ➜ **Đáp án: 300 giây (5 phút)**
7. Máy ảo Reserved Instances có bị AWS chủ động thu hồi giữa chừng không? ➜ **Đáp án: KHÔNG**
