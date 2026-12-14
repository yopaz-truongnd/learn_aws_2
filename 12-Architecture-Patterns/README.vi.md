# Module 12: Mẫu Kiến Trúc (Architecture Patterns)

## Tổng Quan
Module này trình bày các mẫu kiến trúc và nguyên tắc thiết kế phổ biến trên AWS, rất cần cho kỳ thi Solutions Architect.

## Mục Tiêu Học Tập
- Thiết kế kiến trúc nhiều tầng (multi-tier)
- Triển khai kiến trúc serverless
- Xây hệ thống hướng sự kiện
- Thiết kế cho tính sẵn sàng cao và khôi phục thảm hoạ
- Tối ưu kiến trúc về chi phí và hiệu năng

---

## 1. Ôn Lại Well-Architected Framework

### Sáu trụ cột

1. **Operational Excellence** (vận hành xuất sắc): chạy và giám sát hệ thống
2. **Security** (bảo mật): bảo vệ dữ liệu và hệ thống
3. **Reliability** (độ tin cậy): phục hồi sau lỗi, đáp ứng nhu cầu
4. **Performance Efficiency** (hiệu quả hiệu năng): dùng tài nguyên hiệu quả
5. **Cost Optimization** (tối ưu chi phí): tránh chi phí không cần thiết
6. **Sustainability** (bền vững): giảm tác động tới môi trường

### Nguyên tắc thiết kế
- **Đừng đoán dung lượng**: dùng auto scaling
- **Thử nghiệm ở quy mô production**: cloud khiến việc này hợp túi tiền
- **Tự động hoá**: IaC, CI/CD
- **Để kiến trúc tiến hoá được**: thích ứng với thay đổi
- **Dẫn dắt kiến trúc bằng dữ liệu**: metric CloudWatch
- **Cải thiện qua game day**: giả lập sự cố

---

## 2. Mẫu Kiến Trúc Nhiều Tầng

### Kiến trúc 3 tầng kinh điển

```
┌─────────────────────────────────────────────┐
│              Users / Internet               │
└─────────────────┬───────────────────────────┘
                  │
┌─────────────────▼───────────────────────────┐
│         Presentation Tier (Web)             │
│  CloudFront → Route 53 → ALB → EC2/ECS     │
│              Auto Scaling Group             │
└─────────────────┬───────────────────────────┘
                  │
┌─────────────────▼───────────────────────────┐
│          Application Tier (Logic)           │
│         ALB → EC2/ECS/Lambda                │
│         Auto Scaling Group                  │
└─────────────────┬───────────────────────────┘
                  │
┌─────────────────▼───────────────────────────┐
│           Data Tier (Database)              │
│     RDS Multi-AZ / Aurora / DynamoDB        │
│           ElastiCache (Caching)             │
│              S3 (Storage)                   │
└─────────────────────────────────────────────┘
```

### Thành phần chính
- **Route 53**: DNS và health check
- **CloudFront**: CDN cho nội dung tĩnh
- **ALB**: cân bằng tải layer 7
- **EC2 Auto Scaling**: scale ngang
- **Triển khai Multi-AZ**: sẵn sàng cao
- **RDS có Read Replica**: mở rộng database
- **ElastiCache**: giảm tải database

### Best Practice
- ✅ Triển khai trên nhiều AZ
- ✅ Dùng Auto Scaling để co giãn
- ✅ Có các tầng cache
- ✅ Tách phần hiển thị, logic và dữ liệu
- ✅ Dùng dịch vụ được quản lý khi có thể

---

## 3. Mẫu Kiến Trúc Serverless

### Ứng dụng web serverless

```
┌─────────────────────────────────────────────┐
│                  Users                      │
└─────────────────┬───────────────────────────┘
                  │
┌─────────────────▼───────────────────────────┐
│    CloudFront + S3 (Static Website)         │
└─────────────────┬───────────────────────────┘
                  │
┌─────────────────▼───────────────────────────┐
│    API Gateway (REST/WebSocket API)         │
└─────────────────┬───────────────────────────┘
                  │
┌─────────────────▼───────────────────────────┐
│         Lambda Functions (Compute)          │
└────┬──────────────────────────────────┬─────┘
     │                                   │
┌────▼──────────────┐         ┌─────────▼─────┐
│  DynamoDB         │         │  S3 Bucket    │
│  (NoSQL Database) │         │  (Storage)    │
└───────────────────┘         └───────────────┘
```

### Thành phần serverless
- **S3**: host website tĩnh
- **CloudFront**: CDN toàn cầu
- **API Gateway**: endpoint API kiểu RESTful
- **Lambda**: compute serverless
- **DynamoDB**: database NoSQL
- **Cognito**: xác thực người dùng
- **Step Functions**: điều phối

### Lợi ích
- ✅ Không phải quản lý server
- ✅ Tự động mở rộng
- ✅ Trả theo mức dùng
- ✅ Sẵn sàng cao có sẵn
- ✅ Giảm công vận hành

### Trường hợp dùng
- Ứng dụng web
- Backend cho ứng dụng di động
- Backend API
- Xử lý file thời gian thực
- Xử lý luồng dữ liệu

---

## 4. Kiến Trúc Hướng Sự Kiện (Event-Driven)

### Mẫu event-driven

```
┌──────────────┐
│   Producers  │ (S3, DynamoDB, IoT, Custom Apps)
└──────┬───────┘
       │
┌──────▼───────────────────────────────────────┐
│         Event Bus / Queue / Stream           │
│   EventBridge / SNS / SQS / Kinesis          │
└──────┬───────────────────────────────────────┘
       │
┌──────▼───────┐
│  Consumers   │ (Lambda, ECS, EC2, SQS)
└──────────────┘
```

### Nguồn sự kiện
- **S3 Event**: object được tạo, bị xoá
- **DynamoDB Streams**: thay đổi trong bảng
- **Kinesis**: luồng dữ liệu thời gian thực
- **SNS**: messaging kiểu pub/sub
- **SQS**: hàng đợi message
- **EventBridge**: event bus cho dịch vụ AWS, SaaS, ứng dụng riêng

### Các mẫu

**Mẫu Pub/Sub (SNS)**
- Publisher gửi message vào topic
- Nhiều subscriber cùng nhận
- Mẫu fan-out

**Mẫu Queue (SQS)**
- Producer gửi message vào queue
- Consumer poll và xử lý
- Tách rời và làm đệm

**Mẫu Stream (Kinesis)**
- Truyền dữ liệu thời gian thực
- Nhiều consumer đọc cùng một stream
- Xử lý đúng thứ tự trong từng partition

### Lợi ích
- ✅ Tách rời (loose coupling)
- ✅ Mở rộng được
- ✅ Chịu lỗi tốt
- ✅ Linh hoạt
- ✅ Xử lý thời gian thực

---

## 5. Kiến Trúc Microservices

### Microservices trên AWS

```
┌─────────────────────────────────────────────┐
│              API Gateway                    │
└──┬──────┬──────┬──────┬──────┬─────────────┘
   │      │      │      │      │
   ▼      ▼      ▼      ▼      ▼
┌──────┐┌──────┐┌──────┐┌──────┐┌──────┐
│User  ││Order ││Pay   ││Inv   ││Ship  │
│Svc   ││Svc   ││Svc   ││Svc   ││Svc   │
│Lambda││ECS   ││Lambda││ECS   ││Lambda│
└──┬───┘└──┬───┘└──┬───┘└──┬───┘└──┬───┘
   │       │       │       │       │
   ▼       ▼       ▼       ▼       ▼
┌──────┐┌──────┐┌──────┐┌──────┐┌──────┐
│Dynamo││RDS   ││Dynamo││RDS   ││S3    │
│DB    ││Aurora││DB    ││Aurora││      │
└──────┘└──────┘└──────┘└──────┘└──────┘
```

### Công cụ cho microservices
- **Compute**: Lambda, ECS, EKS
- **Quản lý API**: API Gateway, ALB
- **Service Discovery**: AWS Cloud Map, ECS Service Discovery
- **Giao tiếp**: SQS, SNS, EventBridge
- **Điều phối**: Step Functions
- **Giám sát**: CloudWatch, X-Ray

### Lợi ích
- ✅ Triển khai độc lập
- ✅ Mỗi service chọn công nghệ riêng
- ✅ Cách ly lỗi
- ✅ Scale theo từng service
- ✅ Các team tự chủ

---

## 6. Mẫu Sẵn Sàng Cao (High Availability)

### Triển khai Multi-AZ

**Active-Active**
```
Region: us-east-1
┌─────────────────────────────────────────────┐
│              Route 53 (Weighted)            │
└──────────────┬─────────────┬────────────────┘
               │             │
    ┌──────────▼──────┐  ┌──▼─────────────┐
    │   AZ-1a         │  │   AZ-1b        │
    │   ALB           │  │   ALB          │
    │   EC2 Fleet     │  │   EC2 Fleet    │
    │   RDS Primary   │  │   RDS Standby  │
    └─────────────────┘  └────────────────┘
```

**Active-Passive**
```
Primary Region: us-east-1        Standby Region: us-west-2
┌─────────────────────┐         ┌─────────────────────┐
│  Route 53 Failover  │         │   Route 53 Failover │
│     (Primary)       │         │    (Secondary)      │
│  ┌──────────────┐   │         │  ┌──────────────┐   │
│  │   ALB + EC2  │   │         │  │   ALB + EC2  │   │
│  │   RDS        │───┼────────▶│  │   RDS Replica│   │
│  └──────────────┘   │         │  └──────────────┘   │
└─────────────────────┘         └─────────────────────┘
          (Active)                     (Standby)
```

### Thành phần cho HA
- **Nhiều AZ**: tự động failover
- **Auto Scaling**: thay instance không khoẻ
- **Elastic Load Balancing**: phân phối lưu lượng
- **Route 53**: failover bằng DNS
- **RDS Multi-AZ**: failover database
- **S3**: độ bền 99,999999999%
- **CloudWatch Alarm**: tự động phục hồi

---

## 7. Chiến Lược Khôi Phục Thảm Hoạ

### Các chiến lược DR (RPO/RTO)

**Backup and Restore** (rẻ nhất, chậm nhất)
- **RPO**: vài giờ
- **RTO**: vài giờ đến vài ngày
- Sao lưu vào S3, khi cần thì restore
- Dùng cho: ứng dụng không quan trọng

**Pilot Light** (dịch vụ cốt lõi luôn chạy)
- **RPO**: vài phút
- **RTO**: vài giờ
- Chạy bản tối thiểu (ví dụ sao chép database)
- Scale up khi có sự cố

**Warm Standby** (chạy bản thu nhỏ)
- **RPO**: vài giây
- **RTO**: vài phút
- Đầy đủ chức năng nhưng quy mô nhỏ hơn
- Scale up khi có sự cố

**Multi-Site Active-Active** (đắt, nhanh nhất)
- **RPO**: gần bằng 0
- **RTO**: gần bằng 0
- Production đầy đủ ở nhiều Region
- Route 53 phân phối lưu lượng

### Công cụ DR
- **AWS Backup**: sao lưu tập trung
- **S3 Cross-Region Replication**: sao chép dữ liệu
- **RDS Read Replica**: sao chép database (promote được)
- **Aurora Global Database**: độ trễ < 1 giây
- **DynamoDB Global Tables**: active-active nhiều Region
- **Route 53**: DNS failover
- **CloudFormation**: Infrastructure as Code để triển khai nhanh

---

## 8. Chiến Lược Cache

### Các tầng cache

```
User Request
    ↓
┌─────────────────┐
│   CloudFront    │ (Edge caching)
└────────┬────────┘
         ↓
┌─────────────────┐
│   API Gateway   │ (API caching)
└────────┬────────┘
         ↓
┌─────────────────┐
│   Application   │
└────────┬────────┘
         ↓
┌─────────────────┐
│  ElastiCache/   │ (Database caching)
│     DAX         │
└────────┬────────┘
         ↓
┌─────────────────┐
│    Database     │
└─────────────────┘
```

### Best Practice về cache
- ✅ Cache ở nhiều tầng
- ✅ Đặt TTL hợp lý
- ✅ Có cơ chế invalidate cache
- ✅ Dùng mẫu cache-aside
- ✅ Theo dõi tỷ lệ cache hit

---

## 9. Mẫu Tối Ưu Chi Phí

### Chiến lược

**Right Sizing (chọn đúng cỡ)**
- Dùng metric CloudWatch
- Chọn loại instance phù hợp
- Dùng AWS Compute Optimizer

**Reserved Capacity (cam kết dung lượng)**
- Reserved Instance (1-3 năm)
- Savings Plans
- Reserved capacity cho RDS, ElastiCache...

**Spot Instance**
- Cho workload chịu được gián đoạn
- Xử lý batch, big data
- Tiết kiệm tới 90%

**Auto Scaling**
- Scale in khi thấp điểm
- Scheduled scaling
- Target tracking

**Tối ưu lưu trữ**
- S3 lifecycle policy
- Tối ưu EBS volume
- Xoá snapshot không dùng
- Dùng S3 Intelligent-Tiering

**Serverless**
- Trả theo mức dùng
- Không tốn tiền cho năng lực nhàn rỗi
- Lambda, DynamoDB On-Demand, Fargate

### Giám sát chi phí
- AWS Cost Explorer
- AWS Budgets
- Cost Allocation Tags
- Kiểm tra chi phí của Trusted Advisor

---

## 10. Mẫu Bảo Mật

### Defense in Depth (phòng thủ nhiều lớp)

```
┌─────────────────────────────────────────────┐
│         Edge: WAF, Shield, CloudFront       │
├─────────────────────────────────────────────┤
│         Network: NACL, Security Groups      │
├─────────────────────────────────────────────┤
│         Application: IAM, Cognito           │
├─────────────────────────────────────────────┤
│         Data: KMS, encryption at rest/transit│
└─────────────────────────────────────────────┘
```

### Nguyên tắc bảo mật
- **Quyền tối thiểu**: IAM policy
- **Mã hoá**: khi lưu trữ và khi truyền
- **Cách ly mạng**: private subnet, VPC
- **Giám sát**: CloudTrail, GuardDuty, Config
- **Phản ứng tự động**: EventBridge + Lambda

---

## Tình Huống Luyện Tập

### Tình huống 1: ứng dụng web lưu lượng lớn
**Yêu cầu**: phục vụ hàng triệu người dùng toàn cầu, độ trễ <100ms

**Giải pháp**:
- CloudFront làm CDN toàn cầu
- Route 53 với latency-based routing
- Triển khai nhiều Region có ALB
- Aurora Global Database
- ElastiCache để cache
- Auto Scaling cho compute

### Tình huống 2: xử lý batch tối ưu chi phí
**Yêu cầu**: xử lý tập dữ liệu lớn qua đêm, nhạy về chi phí

**Giải pháp**:
- Spot Instance cho compute (tiết kiệm tới 90%)
- S3 để lưu dữ liệu (lifecycle sang Glacier)
- Lambda điều phối job
- Step Functions cho workflow
- CloudWatch Events để lập lịch

### Tình huống 3: database sẵn sàng cao
**Yêu cầu**: không mất dữ liệu, RTO <1 phút

**Giải pháp**:
- Aurora có Multi-AZ
- Aurora Read Replica ở các Region khác
- Route 53 failover routing
- Automated backup có PITR
- Promote replica ở Region khác khi DR

### Tình huống 4: API serverless
**Yêu cầu**: lưu lượng khó đoán, trả theo mức dùng

**Giải pháp**:
- API Gateway để quản lý API
- Lambda cho compute
- DynamoDB làm database
- Cognito để xác thực
- CloudWatch để giám sát
- X-Ray để truy vết

---

## Anti-Pattern Cần Tránh

❌ **Single Point of Failure** (điểm chết đơn lẻ): luôn triển khai trên nhiều AZ  
❌ **Scale thủ công**: dùng Auto Scaling  
❌ **Kiến trúc monolithic**: tách thành microservices  
❌ **Bỏ qua bảo mật**: phòng thủ nhiều lớp  
❌ **Cấp thừa tài nguyên**: dùng Auto Scaling và right-sizing  
❌ **Không giám sát**: giám sát đầy đủ  
❌ **Ràng buộc chặt (tight coupling)**: dùng queue và kiến trúc hướng sự kiện  
❌ **Không có DR**: chọn chiến lược DR phù hợp  

---

## Các Quyết Định Kiến Trúc Chính

### Chọn compute
- **EC2**: toàn quyền kiểm soát, cần hệ điều hành cụ thể
- **Lambda**: serverless, hướng sự kiện, < 15 phút
- **ECS/EKS**: container, microservices
- **Fargate**: container serverless

### Chọn database
- **RDS/Aurora**: quan hệ, giao dịch ACID
- **DynamoDB**: NoSQL, hiệu năng cao, serverless
- **ElastiCache**: cache trong bộ nhớ
- **Redshift**: data warehouse, phân tích

### Chọn storage
- **S3**: object storage, nội dung tĩnh
- **EBS**: block storage cho EC2
- **EFS**: file storage dùng chung giữa các instance
- **FSx**: file system chuyên dụng (Windows, Lustre)

### Chọn cách tích hợp
- **Đồng bộ**: API Gateway, ALB
- **Bất đồng bộ**: SQS, SNS, EventBridge
- **Streaming**: Kinesis, MSK

---

## Điểm Cần Nhớ

✅ Thiết kế để chịu lỗi (cứ giả định mọi thứ đều hỏng)  
✅ Làm cho co giãn được (auto scaling)  
✅ Tách rời các thành phần (dùng queue, hướng sự kiện)  
✅ Dùng dịch vụ được quản lý (giảm công vận hành)  
✅ Tối ưu chi phí (right-sizing, auto scaling, Spot Instance)  
✅ Bảo mật ở mọi lớp (defense in depth)  
✅ Giám sát mọi thứ (CloudWatch, X-Ray)  
✅ Tự động phục hồi (kiến trúc tự chữa lành)  
✅ Thiết kế cho quy mô toàn cầu (nhiều Region, CloudFront)  
✅ Tư duy cloud-native (tận dụng dịch vụ AWS)  

---

## Tài Liệu Bổ Sung

- [AWS Architecture Center](https://aws.amazon.com/architecture/)
- [AWS Well-Architected Tool](https://aws.amazon.com/well-architected-tool/)
- [AWS Reference Architectures](https://aws.amazon.com/architecture/reference-architecture-diagrams/)
- [AWS This Is My Architecture](https://aws.amazon.com/this-is-my-architecture/)

---

**Module trước**: [Module 11: Analytics](../11-Analytics/README.md)  
**Module tiếp theo**: [Module 13: Cost Optimization](../13-Cost-Optimization/README.md)
