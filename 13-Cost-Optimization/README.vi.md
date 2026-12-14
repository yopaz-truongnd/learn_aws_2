# Module 13: Tối Ưu Chi Phí (Cost Optimization)

## Tổng Quan
Tối ưu chi phí là phần quan trọng của kiến trúc cloud và là một trụ cột của AWS Well-Architected Framework. Module này trình bày các mô hình giá của AWS, công cụ quản lý chi phí và chiến lược tối ưu khoản chi trên AWS.

## Mục Tiêu Học Tập
- Hiểu mô hình giá và các lựa chọn mua của AWS
- Dùng AWS Cost Explorer để phân tích chi phí
- Đặt budget và cảnh báo
- Áp dụng chiến lược tối ưu chi phí
- Dùng hiệu quả các công cụ quản lý chi phí
- Hiểu AWS Free Tier

---

## 1. Nền Tảng Về Giá Của AWS

### Pay-As-You-Go (dùng bao nhiêu trả bấy nhiêu)
- **Không phí trả trước**: chỉ trả cho phần đã dùng
- **Không cam kết tối thiểu**: tăng giảm tuỳ ý
- **Không phí chấm dứt**: ngừng dùng bất cứ lúc nào

### Nguyên tắc tính giá chính

**1. Compute**
- Trả theo thời gian chạy (theo giây hoặc theo giờ)
- Dừng instance thì ngừng trả tiền

**2. Storage**
- Trả theo dữ liệu lưu (theo GB)
- Mỗi storage class có giá khác nhau

**3. Data Transfer**
- **Chiều vào**: thường miễn phí
- **Chiều ra**: tính phí (tuỳ đích)
- **Giữa các dịch vụ AWS cùng Region**: thường miễn phí
- **Giữa các Region**: tính phí

### AWS Free Tier

**Ba loại:**

**1. Always Free (luôn miễn phí)**
- Dịch vụ miễn phí mãi trong hạn mức
- Ví dụ:
  - **Lambda**: 1 triệu request/tháng
  - **DynamoDB**: 25 GB lưu trữ
  - **SNS**: 1 triệu lượt publish/tháng
  - **CloudWatch**: 10 custom metric

**2. 12 Months Free (miễn phí 12 tháng)**
- Miễn phí trong 12 tháng đầu sau khi tạo tài khoản
- Ví dụ:
  - **EC2**: 750 giờ/tháng t2.micro hoặc t3.micro
  - **S3**: 5 GB standard storage
  - **RDS**: 750 giờ/tháng db.t2.micro
  - **CloudFront**: 50 GB data transfer out

**3. Trials (dùng thử)**
- Dùng thử ngắn hạn cho một số dịch vụ
- Ví dụ:
  - **SageMaker**: 250 giờ/2 tháng t2.medium
  - **Redshift**: 750 giờ/2 tháng
  - **Inspector**: dùng thử 90 ngày

### Total Cost of Ownership (TCO - tổng chi phí sở hữu)

**Chi phí on-premises:**
- Phần cứng (server, storage, mạng)
- License phần mềm
- Chi phí datacenter (mặt bằng, điện, làm mát)
- Nhân sự IT (lương, đào tạo)
- Bảo trì và hỗ trợ

**Chi phí AWS:**
- Compute, storage, network
- Giảm hoặc bỏ hẳn chi phí on-premises
- **TCO Calculator**: so sánh on-premises và AWS

---

## 2. Mô Hình Giá EC2

### Tổng quan các lựa chọn mua

| Lựa chọn | Trường hợp dùng | Giảm giá | Cam kết |
|----------|-----------------|----------|---------|
| **On-Demand** | Workload ngắn hạn, khó đoán | Không | Không |
| **Reserved** | Sử dụng ổn định, đoán trước được | Tới 72% | 1 hoặc 3 năm |
| **Savings Plans** | Dùng compute linh hoạt | Tới 72% | 1 hoặc 3 năm |
| **Spot Instances** | Workload chịu lỗi, linh hoạt | Tới 90% | Không |
| **Dedicated Hosts** | Tuân thủ, license | Tuỳ | 1 hoặc 3 năm (tuỳ chọn) |
| **Dedicated Instances** | Cách ly phần cứng | Đắt hơn một chút | Không |

---

### 2.1 On-Demand Instance

**Đặc điểm:**
- Trả theo giây (Linux/Windows, tối thiểu 60 giây)
- Không cam kết dài hạn
- Không trả trước

**Khi nào dùng:**
- **Workload ngắn hạn**: phát triển, kiểm thử
- **Workload khó đoán**: không dự báo được mức dùng
- **Ứng dụng lần đầu triển khai**: đang thử nghiệm
- **Workload đột biến**: mức dùng thất thường

**Ví dụ giá:**
```
t3.medium ở us-east-1: $0.0416/giờ
Chạy 24/7 trong 1 tháng: $0.0416 × 730 giờ = $30.37/tháng
```

---

### 2.2 Reserved Instance (RI)

**Đặc điểm:**
- **Cam kết 1 hoặc 3 năm**
- **Giảm tới 72%** so với On-Demand
- Giữ chỗ dung lượng trong một Availability Zone
- Ba cách thanh toán

**Cách thanh toán:**

**1. All Upfront (trả trước toàn bộ)**
- Trả hết một lần
- Giảm nhiều nhất (~72%)
- Không phí hằng tháng

**2. Partial Upfront (trả trước một phần)**
- Trả trước một phần
- Phí tháng thấp hơn
- Giảm vừa (~50-60%)

**3. No Upfront (không trả trước)**
- Không trả trước
- Trả hằng tháng
- Giảm ít hơn (~40-50%)

**Loại RI:**

**Standard RI:**
- Giảm nhiều nhất (tới 72%)
- Không đổi được instance family
- Đổi được size trong cùng family
- Bán lại được trên RI Marketplace

**Convertible RI:**
- Giảm ít hơn (tới 54%)
- Đổi được instance family, OS, tenancy
- Linh hoạt hơn
- Không bán lại được

**Scheduled RI:**
- Giữ dung lượng theo khung giờ định trước
- Ví dụ: mỗi thứ Sáu 8 giờ - 17 giờ
- **Lưu ý**: không còn bán mới (đời cũ)

**Phạm vi RI:**

**Regional RI:**
- Áp cho mọi AZ trong Region
- Không giữ chỗ dung lượng
- Linh hoạt về size instance

**Zonal RI:**
- Chỉ áp cho một AZ cụ thể
- Giữ chỗ dung lượng ở AZ đó
- Không linh hoạt về size

**Khi nào dùng:**
- Workload ổn định (database, server chạy liên tục)
- Mức dùng đoán trước được
- Dự án dài hạn

**Ví dụ giá:**
```
t3.medium On-Demand: $0.0416/giờ = $304/năm
t3.medium RI (1 năm, All Upfront): ~$182/năm
Tiết kiệm: ~40%

t3.medium RI (3 năm, All Upfront): ~$109/năm
Tiết kiệm: ~65%
```

---

### 2.3 Savings Plans

**Savings Plans là gì?**
- **Mô hình giá linh hoạt**
- Cam kết mức chi ổn định ($/giờ) trong 1 hoặc 3 năm
- Giảm tới 72% so với On-Demand
- Linh hoạt hơn Reserved Instance

**Các loại Savings Plans:**

**1. Compute Savings Plans**
- **Linh hoạt nhất**
- Giảm tới 66%
- Áp cho:
  - EC2 (mọi instance family, size, OS, Region)
  - Fargate
  - Lambda
- Tự áp vào phần sử dụng đủ điều kiện

**2. EC2 Instance Savings Plans**
- Giảm tới 72%
- Áp cho một instance family ở một Region cụ thể
- Linh hoạt về:
  - Size instance (ví dụ large, xlarge)
  - OS (Linux, Windows)
  - Tenancy (shared, dedicated)
- Kém linh hoạt hơn Compute Savings Plans

**3. SageMaker Savings Plans**
- Giảm tới 64%
- Cho SageMaker instance

**Cách thanh toán:**
- All Upfront
- Partial Upfront
- No Upfront

**Cách hoạt động:**
```
Cam kết: $10/giờ trong 1 năm (Compute Savings Plan)

Mức dùng:
- 5× m5.large ở us-east-1: $6/giờ → nằm trong plan
- 3× c5.xlarge ở eu-west-1: $4/giờ → nằm trong plan
- 2× Fargate task: $2/giờ → chỉ được phủ một phần
- Tổng: $12/giờ
  - $10/giờ tính theo giá Savings Plan (đã giảm)
  - $2/giờ tính theo giá On-Demand
```

**Savings Plans và Reserved Instance:**

| Tính năng | Savings Plans | Reserved Instance |
|-----------|---------------|-------------------|
| **Linh hoạt** | Cao (instance family, Region) | Thấp (instance cụ thể) |
| **Giảm giá** | Tới 72% | Tới 72% |
| **Áp cho** | EC2, Fargate, Lambda | Chỉ EC2 |
| **Cam kết** | Mức chi $/giờ | Instance cụ thể |
| **Điều chỉnh** | Tự động | Thủ công |

**Khi nào dùng:**
- Mức dùng ổn định nhưng cần linh hoạt
- Workload nhiều Region
- Dùng trộn EC2, Fargate, Lambda

---

### 2.4 Spot Instance

**Đặc điểm:**
- **Giảm tới 90%** so với On-Demand
- Dùng năng lực EC2 đang dư
- AWS có thể thu hồi, báo trước 2 phút
- Đặt được giá tối đa (tuỳ chọn)

**Spot Instance hoạt động thế nào:**
1. Bạn yêu cầu Spot Instance với giá tối đa của mình
2. Instance chạy khi giá spot < giá tối đa
3. AWS thu hồi khi cần lại năng lực
4. Bạn được báo trước 2 phút

**Khi Spot bị ngắt:**
```
AWS gửi thông báo → báo trước 2 phút → instance bị terminate
```

**Xử lý khi bị terminate:**
- EC2 gửi termination notice vào instance metadata
- Có thông báo qua CloudWatch Events
- Dùng để: lưu công việc, checkpoint, tắt êm

**Loại Spot Request:**

**One-Time Request:**
- Khởi chạy instance một lần
- Request đóng khi đã đáp ứng

**Persistent Request:**
- Request vẫn mở
- Tự khởi chạy lại nếu bị ngắt
- Cho đến khi bạn huỷ request

**Spot Fleet:**
- Tập hợp instance Spot và On-Demand
- Đặt target capacity
- Launch template kèm các loại instance
- Chiến lược:
  - **Lowest price**: lấy từ pool giá rẻ nhất
  - **Diversified**: rải trên mọi pool
  - **Capacity optimized**: chọn pool còn nhiều năng lực nhất
  - **Price capacity optimized**: cân bằng giá và năng lực

**Spot Block (đã ngừng):**
- Giữ Spot Instance trong 1-6 giờ
- Không còn cho người dùng mới

**Khi nào dùng Spot:**
- **Xử lý batch**: phân tích dữ liệu, xử lý ảnh
- **Workload CI/CD**: build server, kiểm thử
- **Big data và analytics**: EMR, Hadoop, Spark
- **Workload container**: ECS, EKS có chịu lỗi
- **Web server sau load balancer**: kèm Auto Scaling
- **High-performance computing (HPC)**

**Khi KHÔNG nên dùng:**
- Database (nguy cơ mất dữ liệu)
- Ứng dụng quan trọng không có khả năng chịu lỗi
- Ứng dụng không chịu được gián đoạn

**Best Practice:**
1. **Đa dạng hoá**: dùng nhiều loại instance và nhiều AZ
2. **Tắt êm**: xử lý termination notice
3. **Checkpoint**: lưu tiến độ định kỳ
4. **Kết hợp On-Demand**: Spot Fleet có On-Demand dự phòng

**Ví dụ giá:**
```
c5.large On-Demand: $0.085/giờ
c5.large Spot: $0.025/giờ (thường gặp)
Tiết kiệm: ~70%

Lưu ý: giá Spot dao động theo cung cầu
```

---

### 2.5 Dedicated Host

**Đặc điểm:**
- **Server EC2 vật lý** dành riêng cho bạn
- Toàn quyền việc đặt instance
- Dùng được license phần mềm gắn theo server đang có
- Lựa chọn đắt nhất

**Trường hợp dùng:**
- **Yêu cầu tuân thủ**: quy định bắt phải có phần cứng riêng
- **License**: Bring Your Own License (BYOL) - license theo socket, theo core
- **Khả năng quan sát**: cần thông tin server vật lý

**Giá:**
- Tính theo host (không theo instance)
- On-Demand hoặc Reserved (1 hoặc 3 năm)

**Dedicated Host và Dedicated Instance:**

| Tính năng | Dedicated Host | Dedicated Instance |
|-----------|----------------|---------------------|
| **Cách ly** | Server vật lý | Cách ly mức phần cứng |
| **Quan sát** | Thấy toàn bộ server | Không thấy server |
| **License** | Hỗ trợ BYOL | BYOL hạn chế |
| **Placement** | Điều khiển được | Không điều khiển được |
| **Giá** | Theo host | Theo instance |
| **Chi phí** | Cao hơn | Thấp hơn host |

---

### 2.6 Capacity Reservation

**Capacity Reservation là gì?**
- **Giữ chỗ dung lượng ở một AZ cụ thể**
- Không cần cam kết
- Tính giá On-Demand dù có dùng hay không

**Khi nào dùng:**
- Đảm bảo có dung lượng cho workload quan trọng
- Nhu cầu dung lượng ngắn hạn
- Tình huống khôi phục thảm hoạ

**Các dạng:**
- **On-Demand Capacity Reservation**: giữ chỗ, không giảm giá
- **Kèm RI hoặc Savings Plans**: vừa được giảm giá vừa giữ chỗ

---

## 3. Giá Của Các Dịch Vụ Khác

### Giá S3

**Thành phần:**
1. **Storage**: theo GB-tháng
2. **Request**: PUT, GET, LIST...
3. **Data Transfer**: dữ liệu truyền ra
4. **Quản lý**: inventory, analytics, replication

**Giá theo storage class (us-east-1):**

| Storage Class | $/GB-tháng | Trường hợp dùng |
|---------------|------------|-----------------|
| **S3 Standard** | $0.023 | Truy cập thường xuyên |
| **S3 Intelligent-Tiering** | $0.023 + $0.0025 giám sát | Không rõ kiểu truy cập |
| **S3 Standard-IA** | $0.0125 | Ít truy cập |
| **S3 One Zone-IA** | $0.01 | Ít truy cập, không quan trọng |
| **S3 Glacier Instant** | $0.004 | Lưu trữ, lấy ra ngay |
| **S3 Glacier Flexible** | $0.0036 | Lưu trữ, lấy sau vài phút đến vài giờ |
| **S3 Glacier Deep Archive** | $0.00099 | Lưu trữ dài hạn, 12-48 giờ |

**Tối ưu chi phí:**
- Dùng đúng storage class
- Lifecycle policy để chuyển object
- S3 Intelligent-Tiering khi không rõ kiểu truy cập
- Xoá các multipart upload dở dang
- Dùng S3 Analytics để hiểu kiểu truy cập

---

### Giá RDS

**Thành phần:**
1. **Giờ instance**: kích thước và loại DB instance
2. **Storage**: GB-tháng (magnetic, SSD, Provisioned IOPS)
3. **I/O request**: với magnetic storage
4. **Backup**: dung lượng sao lưu vượt phần miễn phí
5. **Data Transfer**: dữ liệu truyền ra

**Tối ưu chi phí:**
- Chọn đúng cỡ instance
- Dùng Reserved Instance cho DB production
- Xoá snapshot không cần
- Dùng Aurora Serverless cho workload thay đổi
- Chỉ bật Multi-AZ nơi thật cần

---

### Giá Lambda

**Thành phần:**
1. **Request**: 1 triệu đầu miễn phí, sau đó $0.20 mỗi 1 triệu request
2. **Duration**: GB-giây (bộ nhớ × thời gian chạy)
   - 400.000 GB-giây đầu miễn phí
   - Sau đó $0.0000166667 mỗi GB-giây

**Ví dụ:**
```
Function: bộ nhớ 512 MB, chạy 100ms
Số lượt chạy: 1 triệu/tháng

Phí request: miễn phí (trong free tier)
Duration: 1.000.000 × 0,512 GB × 0,1s = 51.200 GB-giây
Phí: 51.200 - 400.000 = 0 (trong free tier)
Tổng: $0
```

**Tối ưu chi phí:**
- Cấp bộ nhớ đúng mức
- Tối ưu thời gian chạy của function
- Dùng reserved concurrency một cách cân nhắc (bị tính phí kể cả khi không dùng)

---

### Giá Data Transfer

**Quy tắc chung:**

**Miễn phí:**
- Dữ liệu vào (từ internet vào AWS)
- Truyền giữa các dịch vụ cùng Region
- Truyền từ CloudFront tới origin

**Tính phí:**
- Ra internet (giá theo bậc)
- Truyền giữa các Region
- Truyền giữa các AZ (phí nhỏ)

**Bậc giá (chiều ra internet):**
```
10 TB đầu: $0.09/GB
40 TB tiếp theo: $0.085/GB
100 TB tiếp theo: $0.07/GB
Trên 150 TB: $0.05/GB
```

**Tối ưu chi phí:**
- Dùng CloudFront để giảm phí truyền dữ liệu
- Giữ tài nguyên trong cùng Region
- Dùng VPC endpoint để tránh phí dữ liệu qua NAT Gateway
- Nén dữ liệu trước khi truyền

---

## 4. AWS Cost Explorer

### Cost Explorer là gì?
- **Trực quan hoá và phân tích chi phí AWS**
- Đồ thị, biểu đồ tương tác
- Dữ liệu lịch sử (tới 12 tháng)
- Dự báo chi phí tương lai (tới 12 tháng)
- Miễn phí (gọi API thì tính phí)

### Tính năng chính

**1. Báo cáo chi phí và mức dùng:**
- Xem chi phí theo dịch vụ, tài khoản, Region, tag
- Chi tiết theo ngày hoặc tháng
- Lọc và gom nhóm theo nhiều chiều

**2. Đồ thị và biểu đồ:**
- Xu hướng theo thời gian
- Biểu đồ cột, đường
- So sánh xếp chồng

**3. Forecasting (dự báo):**
- Dự đoán chi phí 3-12 tháng tới
- Dựa trên lịch sử sử dụng
- Khoảng tin cậy 80%

**4. Khuyến nghị:**
- Khuyến nghị right-sizing
- Khuyến nghị Reserved Instance
- Khuyến nghị Savings Plan

**5. Tuỳ chọn lọc:**
- **Khoảng thời gian**: 3, 6, 12 tháng gần nhất; tự chọn ngày
- **Độ chi tiết**: ngày, tháng
- **Service**: dịch vụ cụ thể
- **Linked Account**: cho Organizations
- **Region**: theo Region
- **Availability Zone**
- **Instance Type**
- **Usage Type**
- **Tag**: cost allocation tag tự đặt

**6. Gom nhóm theo:**
- Dịch vụ
- Linked account
- Region
- Loại instance
- Loại sử dụng
- Tag

### Trường hợp dùng phổ biến

**1. Tìm khoản gây tốn:**
```
Câu hỏi: dịch vụ nào tốn nhất?
Lọc: 6 tháng gần nhất
Gom theo: Service
Kết quả: EC2 = 60%, RDS = 20%, S3 = 10%, Khác = 10%
```

**2. Theo dõi xu hướng chi phí:**
```
Câu hỏi: chi phí biến động ra sao?
Xem: chi phí từng tháng trong 12 tháng gần nhất
Nhận xét: chi phí tăng 20% trong quý vừa rồi
```

**3. Phân tích theo môi trường:**
```
Câu hỏi: Production và Development tốn bao nhiêu?
Lọc: Tag = Environment
Gom theo: tag Environment
Kết quả: Production = $50K, Development = $10K
```

**4. Phân tích chi phí theo Region:**
```
Câu hỏi: Region nào đắt nhất?
Gom theo: Region
Kết quả: us-east-1 = 70%, eu-west-1 = 20%, ap-south-1 = 10%
```

### Khuyến nghị Reserved Instance

**Cung cấp gì:**
- Phân tích lịch sử dùng On-Demand
- Đề xuất nên mua RI nào
- Cho thấy mức tiết kiệm tiềm năng
- Nhiều kỳ hạn RI (1 năm, 3 năm)
- Nhiều cách thanh toán

**Tiêu chí đề xuất:**
- Dựa trên 7, 30 hoặc 60 ngày sử dụng gần nhất
- Tính tới kiểu sử dụng
- Tối đa hoá mức tiết kiệm

**Ví dụ khuyến nghị:**
```
Loại instance: m5.large ở us-east-1
Hiện tại: On-Demand (chạy 24/7)
Đề xuất: Standard RI 1 năm, All Upfront
Tiết kiệm ước tính: $1.200/năm (40%)
```

### Khuyến nghị Right-Sizing

**Cung cấp gì:**
- Tìm instance dùng không hết công suất
- Đề xuất loại instance nhỏ hơn
- Ước lượng tiền tiết kiệm

**Cách hoạt động:**
- Phân tích metric CloudWatch (CPU, bộ nhớ, mạng)
- Tìm instance luôn dưới ngưỡng
- Đề xuất hạ cỡ

**Ví dụ:**
```
Instance: m5.2xlarge (8 vCPU, 32 GB RAM)
CPU trung bình: 10%
Bộ nhớ trung bình: 20%
Đề xuất: hạ xuống m5.large (2 vCPU, 8 GB RAM)
Tiết kiệm: $150/tháng
```

### Cost Explorer API
- Truy cập dữ liệu chi phí bằng lập trình
- Tự xây dashboard chi phí
- Tự động phân tích chi phí
- **Giá**: $0.01 mỗi request API

---

## 5. AWS Budgets

### AWS Budgets là gì?
- **Đặt ngân sách chi phí và mức dùng**
- Nhận cảnh báo khi vượt
- Theo dõi so với ngưỡng
- Free tier: 2 budget đầu miễn phí, sau đó $0.02/ngày mỗi budget

### Loại budget

**1. Cost Budget:**
- Theo dõi chi phí thực tế
- Cảnh báo khi vượt ngưỡng
- Ví dụ: báo nếu chi phí tháng > $1.000

**2. Usage Budget:**
- Theo dõi mức dùng dịch vụ cụ thể
- Đo bằng đơn vị (giờ, GB, request)
- Ví dụ: báo nếu EC2 dùng > 1.000 giờ/tháng

**3. Savings Plans Budget:**
- Theo dõi mức tận dụng Savings Plans
- Cảnh báo khi tận dụng thấp
- Ví dụ: báo nếu utilization < 90%

**4. Reservation Budget:**
- Theo dõi utilization và coverage của RI
- Cảnh báo khi RI bị bỏ phí
- Ví dụ: báo nếu RI utilization < 80%

### Cấu hình budget

**1. Số tiền:**
- **Fixed**: cùng một mức mỗi kỳ ($1.000/tháng)
- **Planned**: mỗi kỳ một mức (khác nhau theo tháng)

**2. Kỳ budget:**
- Ngày
- Tháng
- Quý
- Năm

**3. Bộ lọc:**
- Dịch vụ cụ thể
- Linked account
- Region
- Tag
- Loại instance

**4. Ngưỡng cảnh báo:**
- Giá trị tuyệt đối ($500)
- Phần trăm ngân sách (80%)
- Dự báo sẽ vượt

**5. Thông báo:**
- Email tới người nhận
- SNS topic (để tự động hoá)
- Chatbot (Slack, Chime)

### Kiểu cảnh báo

**Actual (thực tế):**
- Báo khi chi phí/mức dùng thực tế vượt ngưỡng
- Ví dụ: báo khi chi phí thực > $800

**Forecasted (dự báo):**
- Báo khi dự báo sẽ vượt ngân sách
- Dùng ML để dự đoán
- Ví dụ: báo nếu dự báo cuối tháng vượt $1.000

### Budget Action
- **Phản ứng tự động** khi có cảnh báo budget
- Áp IAM policy
- Dừng EC2 hoặc RDS instance
- Nhắm tới group hoặc user cụ thể

**Ví dụ Budget Action:**
```
Budget: chi phí EC2 hằng tháng
Ngưỡng: 100% ngân sách ($1.000)
Hành động: áp IAM policy chặn khởi chạy EC2 mới
```

### Budget Template
- **Budget cấu hình sẵn** cho tình huống phổ biến
- Zero Spend Budget (giám sát Free Tier)
- Monthly Cost Budget
- Daily Savings Plans Coverage Budget

### Best Practice

**1. Bắt đầu đơn giản:**
- Tạo budget tổng theo tháng
- Thêm budget theo dịch vụ sau

**2. Dùng nhiều ngưỡng:**
- 50% nhắc nhở
- 80% cảnh báo
- 100% nghiêm trọng

**3. Đặt cảnh báo dự báo:**
- Biết sớm nguy cơ vượt ngân sách
- Có thời gian xử lý

**4. Dùng SNS để tự động hoá:**
- Kích hoạt Lambda function
- Tự phản ứng (dừng instance, báo cho team)

**5. Budget theo tag:**
- Ngân sách theo dự án, team hoặc môi trường
- Cần có cost allocation tag

**Ví dụ thiết lập budget:**
```
Tên budget: chi phí AWS hằng tháng
Loại: Cost Budget
Số tiền: $5.000/tháng
Kỳ: hằng tháng

Cảnh báo:
- 50% ($2.500): email tới finance@company.com
- 80% ($4.000): email tới management@company.com
- 100% ($5.000): email + SNS tới ops-team
- Dự báo 100%: email tới CTO

Bộ lọc:
- Mọi dịch vụ
- Mọi Region
```

---

## 6. AWS Cost and Usage Reports (CUR)

### CUR là gì?
- **Dữ liệu chi phí và mức dùng đầy đủ nhất**
- Thông tin hoá đơn chi tiết từng dòng
- Chuyển vào S3 bucket
- Truy vấn được bằng Athena
- Dịch vụ miễn phí (trả phí lưu S3)

### Tính năng chính

**Dữ liệu gồm:**
- Chi tiết từng dòng cho mỗi dịch vụ
- Resource ID
- Lượng sử dụng
- Chi phí và các khoản phí
- Cost allocation tag
- Chi tiết Reserved Instance
- Thông tin Savings Plans

**Định dạng:**
- CSV
- Parquet (nén, dạng cột)

**Độ chi tiết thời gian:**
- Giờ
- Ngày
- Tháng

**Phiên bản:**
- Ghi đè báo cáo cũ
- Tạo phiên bản báo cáo mới

### Thiết lập CUR

**Các bước:**
1. Tạo S3 bucket cho báo cáo
2. Thiết lập CUR trong Billing Console
3. Cấu hình báo cáo:
   - Tên báo cáo
   - Độ chi tiết thời gian
   - Kèm resource ID (tuỳ chọn)
   - Tích hợp dữ liệu (Athena, Redshift, QuickSight)
4. Báo cáo được gửi hằng ngày

**Cấu trúc trong S3:**
```
s3://my-cur-bucket/
  └── reports/
      └── my-cur-report/
          └── 20260101-20260201/
              ├── my-cur-report-Manifest.json
              ├── my-cur-report-00001.parquet
              └── my-cur-report-00002.parquet
```

### Truy vấn CUR bằng Athena

**Thiết lập:**
1. Bật tích hợp Athena trong cài đặt CUR
2. CUR tự tạo bảng Glue
3. Truy vấn bằng Athena

**Ví dụ truy vấn:**

**Tổng chi phí theo dịch vụ:**
```sql
SELECT 
    line_item_product_code,
    SUM(line_item_unblended_cost) AS cost
FROM cur_database.cur_table
WHERE year = '2026' AND month = '01'
GROUP BY line_item_product_code
ORDER BY cost DESC;
```

**Xu hướng chi phí theo ngày:**
```sql
SELECT 
    line_item_usage_start_date,
    SUM(line_item_unblended_cost) AS daily_cost
FROM cur_database.cur_table
WHERE year = '2026' AND month = '01'
GROUP BY line_item_usage_start_date
ORDER BY line_item_usage_start_date;
```

**Chi phí theo tag:**
```sql
SELECT 
    resource_tags_user_environment,
    SUM(line_item_unblended_cost) AS cost
FROM cur_database.cur_table
WHERE year = '2026' AND month = '01'
GROUP BY resource_tags_user_environment;
```

### Trực quan hoá bằng QuickSight
- Nối QuickSight với dữ liệu CUR trong S3
- Tạo dashboard và biểu đồ
- Chia sẻ báo cáo cho các bên liên quan

---

## 7. AWS Cost Allocation Tags

### Cost Allocation Tag là gì?
- **Tag để tổ chức và theo dõi chi phí AWS**
- Cặp key-value gắn vào tài nguyên
- Hiện trong Cost Explorer và CUR
- Theo dõi chi phí theo dự án, team, môi trường

### Loại tag

**1. Tag do AWS sinh:**
- AWS tự gắn
- Tiền tố: `aws:`
- Ví dụ:
  - `aws:createdBy`
  - `aws:cloudformation:stack-name`

**2. Tag do người dùng đặt:**
- Bạn tự tạo
- Cặp key-value tuỳ ý
- Ví dụ:
  - `Environment: Production`
  - `Project: WebApp`
  - `Team: Engineering`
  - `CostCenter: 12345`

### Kích hoạt tag

**Các bước:**
1. Gắn tag cho tài nguyên qua Console hoặc API
2. Vào **Billing → Cost Allocation Tags**
3. **Activate tag do người dùng đặt**
4. Chờ 24 giờ để tag xuất hiện trong báo cáo

### Best Practice

**1. Định ra chiến lược gắn tag:**
- Chuẩn hoá key và value
- Viết thành chính sách
- Bắt buộc bằng Tag Policy của AWS Organizations

**2. Nhóm tag thường dùng:**
- **Environment**: Production, Development, Staging
- **Project**: tên dự án hoặc ứng dụng
- **Owner**: team hoặc người chịu trách nhiệm
- **Cost Center**: để tính phí nội bộ (chargeback)
- **Compliance**: phân loại dữ liệu, yêu cầu tuân thủ

**3. Tự động gắn tag:**
- Dùng CloudFormation hoặc Terraform
- AWS Systems Manager để gắn hàng loạt
- Lambda tự gắn theo tiêu chí

**4. Bắt buộc gắn tag:**
- IAM policy yêu cầu có tag
- AWS Config rule kiểm tra tuân thủ
- Service Control Policy (SCP) trong Organizations

**Ví dụ tagging policy:**
```
Tag bắt buộc:
- Environment: [Production | Development | Staging]
- Project: <TênDựÁn>
- Owner: <ĐịaChỉEmail>
- CostCenter: <MãCostCenter>

Cách bắt buộc:
- IAM policy từ chối tạo tài nguyên thiếu tag bắt buộc
- Config rule đánh dấu tài nguyên không tuân thủ
```

---

## 8. AWS Organizations Và Consolidated Billing

### Consolidated Billing (hoá đơn gộp)

**Là gì?**
- **Một hoá đơn cho mọi tài khoản** trong Organization
- Thanh toán từ master/management account
- Giảm giá theo khối lượng tính trên tất cả tài khoản
- Tính năng miễn phí

**Lợi ích:**

**1. Thanh toán một lần:**
- Một hoá đơn cho mọi tài khoản
- Kế toán đơn giản hơn

**2. Giảm giá theo khối lượng:**
- Cộng dồn mức dùng các tài khoản
- Sớm đạt bậc giá rẻ hơn
- Tiết kiệm phí S3, data transfer của EC2...

**3. Chia sẻ Reserved Instance:**
- RI mua ở tài khoản này dùng được cho tài khoản khác
- Tự động trong toàn tổ chức
- Tắt chia sẻ RI được cho từng tài khoản

**4. Chia sẻ Savings Plans:**
- Giống chia sẻ RI
- Áp cho các member account

**Ví dụ giảm giá theo khối lượng:**
```
Tài khoản A: 5 TB data transfer → $0.09/GB
Tài khoản B: 5 TB data transfer → $0.09/GB
Tài khoản C: 5 TB data transfer → $0.09/GB

Tính riêng: 15 TB × $0.09 = $1.350

Gộp hoá đơn: 15 TB
- 10 TB đầu × $0.09 = $900
- 5 TB tiếp × $0.085 = $425
Tổng: $1.325
Tiết kiệm: $25
```

### Phân bổ chi phí trong Organizations

**Theo dõi chi phí từng tài khoản:**
- Cost Explorer: lọc theo linked account
- CUR: mỗi tài khoản có dòng riêng
- Budgets: đặt theo tài khoản

**Best Practice:**
- Tách tài khoản theo môi trường (Prod, Dev, Test)
- Tách tài khoản theo dự án hoặc team
- Dùng cost allocation tag trên mọi tài khoản

---

## 9. Chiến Lược Tối Ưu Chi Phí

### 1. Right-Sizing

**Right-Sizing là gì?**
- Chọn loại instance khớp nhu cầu thật
- Hạ cỡ tài nguyên cấp thừa
- Là quá trình liên tục

**Cách làm:**
1. **Theo dõi metric**: CPU, bộ nhớ, mạng trên CloudWatch
2. **Tìm tài nguyên dùng ít**: CPU < 20%, bộ nhớ < 40%
3. **Thử instance nhỏ hơn**: xác nhận hiệu năng
4. **Áp dụng**: đổi cỡ trong maintenance window
5. **Theo dõi sau khi đổi**: đảm bảo hiệu năng chấp nhận được

**Công cụ:**
- Cost Explorer Right-Sizing Recommendations
- AWS Compute Optimizer
- Metric và alarm của CloudWatch

**Mức tiết kiệm tiềm năng:**
- Giảm 20-50% chi phí EC2
- Tương tự cho RDS, ElastiCache

---

### 2. Tối Ưu Lựa Chọn Mua

**Chiến lược:**
- RI hoặc Savings Plans cho workload ổn định
- Spot cho workload chịu lỗi, linh hoạt
- On-Demand cho workload đột biến, khó đoán

**Ví dụ phối hợp:**
```
Ứng dụng web:
- Phần nền (70%): Reserved Instance hoặc Savings Plans
- Phần biến động (20%): On-Demand để scale
- Xử lý batch (10%): Spot Instance
```

**Chiến lược RI/Savings Plan:**
- Phân tích kiểu sử dụng
- Bắt đầu với kỳ hạn ngắn (1 năm)
- Tăng dần độ phủ
- Nhắm độ phủ 60-80% cho workload đoán trước được

---

### 3. Auto Scaling

**Lợi ích:**
- Giảm quy mô khi ít dùng
- Tránh cấp thừa
- Chỉ trả cho dung lượng cần

**Áp dụng cho:**
- EC2 Auto Scaling
- DynamoDB Auto Scaling
- Aurora Auto Scaling
- ECS Service Auto Scaling

**Ví dụ:**
```
Ứng dụng không dùng Auto Scaling:
- Cấp theo đỉnh: 10 instance × 24/7
- Chi phí: 10 × 730 giờ × $0.05 = $365/tháng

Có Auto Scaling:
- Trung bình: 4 instance (scale 2-10 theo tải)
- Chi phí: 4 × 730 giờ × $0.05 = $146/tháng
- Tiết kiệm: $219/tháng (60%)
```

---

### 4. Tối Ưu Lưu Trữ

**S3 Lifecycle Policy:**
- Chuyển sang storage class rẻ hơn
- Tự xoá object cũ

**Ví dụ policy:**
```
Ngày 0-30: S3 Standard
Ngày 30-90: S3 Standard-IA
Ngày 90-365: S3 Glacier Flexible Retrieval
Ngày 365+: S3 Glacier Deep Archive hoặc xoá
```

**Tối ưu EBS:**
- Xoá volume không dùng
- Tạo snapshot rồi xoá volume cũ
- Dùng gp3 thay gp2 (rẻ hơn, hiệu năng tốt hơn)
- Xoá snapshot cũ

**Lưu trữ RDS:**
- Xoá automated backup không cần
- Dùng Aurora Serverless cho workload thay đổi
- Đưa dữ liệu cũ sang S3

---

### 5. Tối Ưu Mạng

**Giảm phí truyền dữ liệu:**
- Dùng CloudFront để phân phối nội dung
- Giữ tài nguyên cùng Region
- Dùng VPC endpoint thay NAT Gateway khi gọi dịch vụ AWS
- Nén dữ liệu trước khi truyền

**Ví dụ:**
```
Không có CloudFront:
- 100 TB/tháng từ EC2 ra internet
- Chi phí: 100.000 GB × $0.09 = $9.000

Có CloudFront:
- EC2 tới CloudFront: miễn phí (cùng Region)
- CloudFront ra internet: 100.000 GB × $0.085 = $8.500
- Tiết kiệm: $500/tháng
```

---

### 6. Kiến Trúc Serverless

**Lợi ích:**
- Chỉ trả cho phần dùng thật
- Không tốn tiền cho năng lực nhàn rỗi
- Tự động mở rộng

**Lựa chọn serverless:**
- Lambda thay EC2
- Aurora Serverless thay RDS
- DynamoDB On-Demand thay provisioned
- Fargate thay EC2 để chạy container

**Ví dụ:**
```
Backend API:
- EC2 (t3.medium 24/7): tối thiểu $30/tháng
- Lambda: $0 (trong free tier khi lưu lượng thấp)
  Hoặc $5-10/tháng khi lưu lượng vừa
```

---

### 7. Xoá Tài Nguyên Không Dùng

**Lãng phí thường gặp:**
- EC2 đã stop nhưng chưa terminate (vẫn tính phí EBS)
- EBS volume không gắn vào đâu
- Snapshot cũ
- Elastic IP không dùng
- AMI cũ
- Load Balancer nhàn rỗi
- RDS instance dùng rất ít

**Quy trình dọn dẹp:**
- Dùng AWS Config để tìm tài nguyên không dùng
- Gắn tag để biết chủ sở hữu
- Tự động dọn bằng Lambda
- Rà soát định kỳ (tháng hoặc quý)

---

### 8. Dùng AWS Compute Optimizer

**Compute Optimizer là gì?**
- **Khuyến nghị dựa trên ML**
- Loại EC2 instance tối ưu
- Cấu hình Auto Scaling group
- Cấu hình EBS volume
- Mức bộ nhớ cho Lambda function

**Cách hoạt động:**
- Phân tích metric CloudWatch
- Dùng machine learning
- Đề xuất cấu hình tối ưu
- Ước lượng tiền tiết kiệm

**Giá:**
- Miễn phí với khuyến nghị dựa trên 14 ngày gần nhất
- Khuyến nghị nâng cao (3 tháng): tính thêm phí

---

### 9. Theo Dõi Và Rà Soát Định Kỳ

**Lập nhịp rà soát:**
- Hằng tuần: theo dõi budget và cảnh báo
- Hằng tháng: xem Cost Explorer, tìm bất thường
- Hằng quý: phân tích sâu, right-sizing, rà RI/SP
- Hằng năm: hoạch định chiến lược, phân tích TCO

**Chỉ số cần theo dõi:**
- Tổng chi phí tháng
- Chi phí theo dịch vụ
- Chi phí theo môi trường/dự án
- Chi phí trên mỗi khách hàng (với SaaS)
- Xu hướng (tháng so tháng, năm so năm)

---

## 10. Công Cụ Quản Lý Chi Phí Khác

### AWS Trusted Advisor

**Là gì?**
- **Tự động kiểm tra theo best practice**
- Khuyến nghị tối ưu chi phí
- Thuộc các gói Support

**Kiểm tra về chi phí:**

**Mức miễn phí (Basic/Developer Support):**
- Service limit
- Một số kiểm tra bảo mật

**Mức đầy đủ (Business/Enterprise Support):**
- EC2 instance dùng ít
- RDS instance nhàn rỗi
- Elastic IP không gắn
- EBS volume tận dụng thấp
- RI bị bỏ phí
- Tối ưu EC2 Reserved Instance

**Cách truy cập:**
- AWS Console → Trusted Advisor
- API để truy cập bằng lập trình
- CloudWatch Events để tự động hành động

---

### AWS Pricing Calculator

**Là gì?**
- **Ước tính chi phí dịch vụ AWS**
- Lập bảng dự toán chi tiết
- Chia sẻ và xuất dự toán

**Tính năng:**
- Cấu hình từng dịch vụ
- Nhiều mô hình giá
- Giá theo Region
- Gom nhóm (theo dịch vụ, theo tầng kiến trúc)
- Xuất CSV, PDF

**Trường hợp dùng:**
- Lên kế hoạch kiến trúc
- Xin duyệt ngân sách
- Tính chi phí cho proof of concept
- Lập kế hoạch migration

**Ví dụ:**
```
Kiến trúc: ứng dụng web
- 3× EC2 m5.large (On-Demand): $182/tháng
- Application Load Balancer: $25/tháng
- RDS db.m5.large (Multi-AZ): $300/tháng
- 500 GB S3 Standard: $11.50/tháng
- 1 TB data transfer: $90/tháng
Tổng: $608.50/tháng
```

---

### AWS Migration Hub (phân tích TCO)

**Migration Evaluator** (trước là TSO Logic):
- Dựng business case cho việc lên cloud
- Đánh giá hạ tầng on-premises
- Dự báo chi phí AWS
- So sánh TCO (on-premises và AWS)

---

### Công Cụ Bên Thứ Ba

**Lựa chọn phổ biến:**
- **CloudHealth** (VMware): quản lý chi phí multi-cloud
- **CloudCheckr**: tối ưu chi phí và bảo mật
- **Spot.io**: tự động quản lý Spot Instance
- **ProsperOps**: tự động quản lý RI/SP
- **Kubecost**: giám sát chi phí Kubernetes

---

## 11. Trụ Cột Tối Ưu Chi Phí (Well-Architected)

### AWS Well-Architected Framework - Cost Optimization

**5 nguyên tắc thiết kế:**

**1. Implement Cloud Financial Management** (quản trị tài chính cloud)
- Minh bạch chi phí
- Có team hoặc người chuyên trách
- Rà soát định kỳ

**2. Adopt a Consumption Model** (theo mô hình tiêu dùng)
- Chỉ trả cho phần dùng
- Tăng giảm theo nhu cầu
- Không cấp thừa

**3. Measure Overall Efficiency** (đo hiệu quả tổng thể)
- Đo giá trị kinh doanh
- Chi phí trên mỗi giao dịch
- Chi phí trên mỗi người dùng

**4. Stop Spending on Undifferentiated Heavy Lifting** (ngừng tốn tiền cho việc nặng không tạo khác biệt)
- Dùng dịch vụ được quản lý
- Tập trung vào giá trị kinh doanh, không phải hạ tầng

**5. Analyze and Attribute Expenditure** (phân tích và quy chi phí về đúng nơi)
- Biết ai đang chi gì
- Cost allocation tag
- Mô hình chargeback/showback

**Best Practice:**
- Thực hành Cloud Financial Management
- Nắm rõ chi tiêu và mức sử dụng
- Dùng tài nguyên hiệu quả về chi phí
- Quản lý cung và cầu
- Tối ưu dần theo thời gian

---

## 12. Tổng Hợp Mẹo Thi

### Khái niệm chính

✅ **Mô hình giá EC2**
- **On-Demand**: không cam kết, ngắn hạn
- **Reserved**: cam kết 1-3 năm, tiết kiệm tới 72%
- **Savings Plans**: linh hoạt, cam kết $/giờ
- **Spot**: tiết kiệm tới 90%, có thể bị ngắt
- **Dedicated Hosts**: BYOL, tuân thủ

✅ **Cost Explorer**
- Trực quan hoá và phân tích chi phí
- Dự báo
- Khuyến nghị right-sizing và RI
- Lọc và gom theo tag, dịch vụ, Region

✅ **AWS Budgets**
- Đặt budget chi phí và mức dùng
- Cảnh báo thực tế và dự báo
- 4 loại: Cost, Usage, Savings Plans, Reservation
- Budget Action để tự động hoá

✅ **Cost Allocation Tags**
- Theo dõi chi phí theo dự án, team, môi trường
- Phải kích hoạt trong Billing Console
- Hiện trong Cost Explorer và CUR sau 24 giờ

✅ **Consolidated Billing**
- Một hoá đơn cho mọi tài khoản trong Organization
- Giảm giá theo khối lượng gộp
- Chia sẻ RI và Savings Plans

✅ **Chiến lược tối ưu**
- Right-sizing (instance khớp workload)
- RI/Savings Plans cho workload ổn định
- Spot cho workload chịu lỗi
- Auto Scaling để tránh cấp thừa
- S3 Lifecycle policy
- Xoá tài nguyên không dùng

### Tình huống hay gặp

**Tình huống 1: giảm chi phí EC2 cho workload ổn định**
- **Giải pháp**: mua Reserved Instance hoặc Savings Plans
- Cam kết 1 hoặc 3 năm, tiết kiệm tới 72%

**Tình huống 2: workload xử lý batch, thời gian linh hoạt**
- **Giải pháp**: Spot Instance
- Tiết kiệm tới 90%, xử lý gián đoạn cho êm

**Tình huống 3: theo dõi chi phí theo dự án**
- **Giải pháp**: cost allocation tag
- Gắn tag Project cho tài nguyên, lọc trong Cost Explorer

**Tình huống 4: cảnh báo khi chi phí tháng vượt $5.000**
- **Giải pháp**: AWS Budgets
- Tạo cost budget với ngưỡng cảnh báo $5.000

**Tình huống 5: tìm EC2 instance dùng không hết**
- **Giải pháp**: Cost Explorer Right-Sizing Recommendations
- Hoặc AWS Compute Optimizer

**Tình huống 6: giảm phí lưu S3 cho dữ liệu cũ**
- **Giải pháp**: S3 Lifecycle policy
- Chuyển sang Glacier hoặc Deep Archive sau X ngày

**Tình huống 7: phân tích và truy vấn chi phí chi tiết**
- **Giải pháp**: Cost and Usage Reports (CUR) + Athena
- Truy vấn bằng SQL theo ý mình

**Tình huống 8: một hoá đơn cho nhiều tài khoản AWS**
- **Giải pháp**: AWS Organizations với Consolidated Billing
- Giảm giá theo khối lượng và chia sẻ RI

---

## 13. Bài Thực Hành

### Lab 1: Cost Explorer
1. Mở Cost Explorer trong Billing Console
2. Xem chi phí 6 tháng gần nhất
3. Gom theo Service
4. Lọc theo một tag cụ thể
5. Tạo dự báo 3 tháng tới

### Lab 2: AWS Budgets
1. Tạo cost budget hằng tháng ($100)
2. Đặt ngưỡng cảnh báo (50%, 80%, 100%)
3. Cấu hình thông báo email
4. Thử bằng cách tạo tài nguyên để kích cảnh báo

### Lab 3: Cost Allocation Tags
1. Gắn tag Environment và Project cho EC2 instance
2. Activate tag trong Billing Console
3. Chờ 24 giờ
4. Lọc Cost Explorer theo tag

### Lab 4: Mua Reserved Instance
1. Xem khuyến nghị RI trong Cost Explorer
2. Phân tích mức tiết kiệm
3. Mua RI 1 năm cho workload ổn định (thử với t3.micro)
4. Kiểm tra RI được áp ở hoá đơn kế tiếp

### Lab 5: Right-Sizing
1. Khởi chạy một EC2 instance quá cỡ (ví dụ m5.xlarge)
2. Theo dõi metric CloudWatch (CPU, network)
3. Dùng khuyến nghị right-sizing của Cost Explorer
4. Hạ xuống loại instance phù hợp

---

## 14. Tài Liệu Bổ Sung

### Tài liệu AWS
- [AWS Pricing](https://aws.amazon.com/pricing/)
- [Cost Management](https://aws.amazon.com/aws-cost-management/)
- [Cost Explorer](https://aws.amazon.com/aws-cost-management/aws-cost-explorer/)
- [AWS Budgets](https://aws.amazon.com/aws-cost-management/aws-budgets/)
- [Well-Architected Cost Optimization](https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/)

### Công cụ
- [AWS Pricing Calculator](https://calculator.aws/)
- [AWS TCO Calculator (Legacy)](https://aws.amazon.com/tco-calculator/)
- [AWS Free Tier](https://aws.amazon.com/free/)

### Whitepaper
- Cost Optimization Pillar - AWS Well-Architected Framework
- Cost Optimization Best Practices

---

## Tra Cứu Nhanh

| Công cụ | Mục đích | Tính năng chính |
|---------|----------|-----------------|
| **Cost Explorer** | Trực quan hoá và phân tích chi phí | Đồ thị, dự báo, khuyến nghị |
| **AWS Budgets** | Đặt budget chi phí/mức dùng | Cảnh báo, action, theo dõi |
| **CUR** | Dữ liệu hoá đơn chi tiết | Từng dòng, truy vấn bằng Athena |
| **Cost Allocation Tags** | Theo dõi chi phí theo nhóm | Gắn tag, lọc trong công cụ |
| **Trusted Advisor** | Kiểm tra best practice | Khuyến nghị tối ưu chi phí |
| **Pricing Calculator** | Ước tính chi phí | Lập kế hoạch và ngân sách |
| **Compute Optimizer** | Khuyến nghị bằng ML | Loại và cỡ instance tối ưu |
| **Consolidated Billing** | Một hoá đơn cho Organization | Giảm theo khối lượng, chia sẻ RI |

---

**Module tiếp theo:** [14-Practice →](../14-Practice/README.md)

**Module trước:** [← 12-Architecture-Patterns](../12-Architecture-Patterns/README.md)
