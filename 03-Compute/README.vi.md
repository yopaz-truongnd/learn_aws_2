# Module 03: Dịch Vụ Tính Toán (Compute)

## 📚 Tổng Quan

Các dịch vụ compute của AWS cho kỳ thi SAA-C03: EC2, Lambda, container, Auto Scaling và Load Balancer.

**Tỷ trọng trong đề thi**: khoảng 20-25%

---

## 🎯 Dịch Vụ Chính

1. **Amazon EC2** - máy chủ ảo
2. **AWS Lambda** - hàm serverless
3. **Auto Scaling** - tự động quản lý năng lực
4. **Elastic Load Balancing** - phân phối lưu lượng
5. **ECS/EKS/Fargate** - dịch vụ container
6. **Elastic Beanstalk** - triển khai kiểu PaaS

---

## 1. Amazon EC2

### Loại instance (PHẢI NHỚ)
- **C** - Compute Optimized (tối ưu CPU)
- **R** - Memory Optimized (tối ưu RAM)
- **M** - General Purpose (đa dụng, cân bằng)
- **T** - Burstable Performance (hiệu năng tăng vọt khi cần)
- **I/D/H** - Storage Optimized (tối ưu lưu trữ)

### Mô hình giá
| Mô hình | Mức giảm | Trường hợp dùng |
|---------|----------|-----------------|
| On-Demand | Không | Ngắn hạn, khó dự đoán |
| Reserved (1-3 năm) | Tới 72% | Tải ổn định |
| Savings Plans | Tới 66% | Cam kết linh hoạt |
| Spot | Tới 90% | Workload chịu được gián đoạn |
| Dedicated | Không | Tuân thủ, license |

### Placement Group
- **Cluster**: độ trễ thấp, cùng một AZ
- **Spread**: tối đa 7 instance/AZ, cho ứng dụng quan trọng
- **Partition**: ứng dụng phân tán (Hadoop, Kafka)

---

## 2. Auto Scaling

### Scaling policy
1. **Target Tracking**: giữ một chỉ số ở mức mục tiêu (ví dụ CPU 50%)
2. **Step Scaling**: thêm/bớt theo alarm
3. **Scheduled**: scale theo lịch
4. **Predictive**: dự báo bằng machine learning

### Khái niệm chính
- Min/Desired/Max capacity
- Health check
- Lifecycle hook
- Cooldown period (mặc định 300 giây)

---

## 3. Elastic Load Balancing

| Loại | Layer | Trường hợp dùng | Tính năng |
|------|-------|-----------------|-----------|
| ALB | 7 (HTTP/HTTPS) | Microservices, container | Định tuyến theo path/host, target là Lambda |
| NLB | 4 (TCP/UDP) | Hiệu năng cực cao | IP tĩnh, hàng triệu request/giây |
| GWLB | 3 (Network) | Thiết bị ảo (virtual appliance) | Firewall, IDS |
| CLB | 4 & 7 | Hệ thống cũ | Không khuyến nghị |

### Tính năng
- Health check
- Sticky session
- Cross-zone load balancing
- SSL/TLS termination

---

## 4. AWS Lambda

### Giới hạn
- Thời gian chạy tối đa: **15 phút**
- Bộ nhớ: 128 MB - 10 GB
- Dung lượng /tmp: 512 MB - 10 GB
- Số lượt chạy đồng thời: 1.000 (mặc định)

### Kiểu gọi (invocation)
1. **Đồng bộ (synchronous)**: API Gateway, CLI
2. **Bất đồng bộ (asynchronous)**: S3, SNS, EventBridge
3. **Event Source Mapping**: SQS, Kinesis, DynamoDB Streams

### Giá
- $0.20 cho mỗi 1 triệu request
- $0.00001667 cho mỗi GB-giây

---

## 5. Dịch Vụ Container

### ECS (Elastic Container Service)
**Launch type:**
- **EC2**: bạn tự quản lý instance
- **Fargate**: serverless, AWS quản lý

**Thành phần:**
- Task Definition
- Task
- Service
- Cluster

### EKS (Elastic Kubernetes Service)
- Kubernetes do AWS quản lý
- Tương thích K8s chuẩn
- Phí cluster $0.10/giờ

### Fargate
- Container serverless
- Dùng được với ECS và EKS
- Trả tiền theo task

---

## 6. Dịch Vụ Khác

### Elastic Beanstalk (PaaS)
- Bạn đưa code lên, AWS lo hạ tầng
- Hỗ trợ: Java, .NET, PHP, Node.js, Python, Ruby, Go, Docker
- Có sẵn auto scaling và load balancing

### AWS Batch
- Xử lý theo lô (batch) do AWS quản lý
- Tự động cấp phát tài nguyên
- Dùng Spot instance để tiết kiệm

### Lightsail
- VPS đơn giản
- Giá cố định hằng tháng
- Có template cấu hình sẵn

---

## 🎯 Mẹo Thi

### Cây quyết định
```
Cần compute?
├─ Chạy code không cần server? → Lambda
├─ Container?
│  ├─ Không muốn quản lý server? → Fargate
│  ├─ Dùng Kubernetes? → EKS
│  └─ Điều phối kiểu AWS? → ECS
├─ Chỉ muốn đưa code lên? → Elastic Beanstalk
└─ Cần toàn quyền kiểm soát? → EC2
```

### Tình huống thường gặp
- **Tải biến động** → Auto Scaling + Spot
- **Mạng độ trễ thấp nhất** → Cluster placement group
- **Định tuyến theo nội dung** → ALB
- **Hàng triệu request/giây, IP tĩnh** → NLB
- **Tải ổn định trong 3 năm** → Reserved Instance
- **Batch job chịu được lỗi** → Spot Instance
- **Chạy code theo sự kiện** → Lambda
- **Container serverless** → Fargate

### Điểm cần nhớ
- EC2 instance store = tạm thời (mất dữ liệu khi stop)
- EBS = block storage bền vững (gắn với một AZ)
- Instance dòng T = CPU burstable
- Spot instance = báo trước 2 phút trước khi bị thu hồi
- Lambda chạy tối đa 15 phút
- ALB = Layer 7, định tuyến theo nội dung
- NLB = Layer 4, hiệu năng cực cao
- Auto Scaling đảm bảo số lượng trong khoảng min/max

---

**Thời gian học ước tính**: 8-10 giờ  
**Độ khó**: ⭐⭐⭐

[⬅️ Trước: IAM](../02-IAM/README.md) | [Tiếp: Storage ➡️](../04-Storage/README.md) | [📚 Trang chính](../README.md)
