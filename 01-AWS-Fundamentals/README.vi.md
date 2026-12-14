# Module 01: Nền Tảng AWS (AWS Fundamentals)

## 📚 Tổng Quan

Module này trình bày những khái niệm nền tảng của Amazon Web Services (AWS) cần thiết cho kỳ thi AWS Certified Solutions Architect - Associate (SAA-C03). Nắm vững phần này là điều kiện quan trọng để thiết kế và triển khai ứng dụng trên AWS.

**Tỷ trọng trong đề thi**: Nền tảng cho mọi domain khác (chỉ khoảng 10% câu hỏi trực tiếp, nhưng không thể thiếu để hiểu các phần còn lại)

---

## 🎯 Mục Tiêu Học Tập

Sau module này, bạn có thể:

- ✅ Giải thích hạ tầng toàn cầu của AWS (Region, Availability Zone, Edge Location)
- ✅ Sử dụng AWS Management Console và AWS CLI
- ✅ Hiểu 6 trụ cột của AWS Well-Architected Framework
- ✅ Nhận biết mô hình trách nhiệm chung (Shared Responsibility Model)
- ✅ Trình bày những điều cơ bản về quản lý tài khoản và thanh toán AWS
- ✅ Giải thích các nhóm dịch vụ AWS và khi nào dùng chúng

---

## 📖 Mục Lục

1. Hạ tầng toàn cầu của AWS
2. Công cụ quản lý AWS
3. AWS Well-Architected Framework
4. Mô hình trách nhiệm chung
5. Quản lý tài khoản AWS
6. Các nhóm dịch vụ AWS
7. Mẹo thi
8. Câu hỏi luyện tập

---

## 1. Hạ Tầng Toàn Cầu Của AWS

### 1.1 Region

**Region là gì?**
- Một khu vực địa lý chứa nhiều Availability Zone
- Hoàn toàn độc lập và cô lập với các Region khác
- Hiện có hơn 30 Region trên toàn cầu

**Đặc điểm chính:**
- Mỗi Region có một mã riêng (ví dụ `us-east-1`, `eu-west-1`)
- Dữ liệu không rời khỏi Region trừ khi bạn chủ động cấu hình
- Giá dịch vụ khác nhau giữa các Region
- Không phải dịch vụ nào cũng có ở mọi Region

**Cách chọn Region:**
```
Cân nhắc các yếu tố sau:
1. Compliance (tuân thủ) - Yêu cầu về chủ quyền dữ liệu
2. Khoảng cách - Độ trễ tới người dùng cuối
3. Dịch vụ sẵn có - Không phải Region nào cũng đủ dịch vụ
4. Giá - Chi phí khác nhau theo Region
```

**Mẹo thi**: 🎯 Chọn Region gần người dùng nhất để giảm độ trễ.

### 1.2 Availability Zone (AZ)

**Availability Zone là gì?**
- Một hoặc nhiều data center tách biệt trong cùng một Region
- Mỗi AZ có nguồn điện, hệ thống làm mát và mạng độc lập
- Kết nối với các AZ khác bằng đường truyền độ trễ thấp
- Mỗi Region có tối thiểu 3 AZ (phần lớn có 3-6)

**Đặc điểm chính:**
- AZ được đặt tên dạng `us-east-1a`, `us-east-1b`, `us-east-1c`...
- Được cô lập khỏi sự cố ở AZ khác
- Giúp đạt tính sẵn sàng cao (high availability) và khả năng chịu lỗi (fault tolerance)
- Khoảng 100 AZ trên toàn cầu

**Mô hình triển khai Multi-AZ:**
```
Region: us-east-1
├── AZ: us-east-1a
│   ├── Application Server 1
│   └── Database Primary
├── AZ: us-east-1b
│   ├── Application Server 2
│   └── Database Standby
└── AZ: us-east-1c
    └── Application Server 3
```

**Mẹo thi**: 🎯 Luôn triển khai trên nhiều AZ để có tính sẵn sàng cao.

### 1.3 Edge Location

**Edge Location là gì?**
- Điểm cuối (endpoint) của các dịch vụ AWS như CloudFront và Route 53
- Dùng để cache nội dung gần người dùng cuối hơn
- Hơn 400 Edge Location trên toàn cầu (nhiều hơn số Region)
- Là một phần của mạng toàn cầu AWS

**Trường hợp sử dụng:**
- Mạng phân phối nội dung (CloudFront)
- Dịch vụ DNS (Route 53)
- AWS WAF và Shield
- Lambda@Edge

**Mẹo thi**: 🎯 Edge Location ≠ Region. Chúng dùng để cache và truy cập độ trễ thấp.

### 1.4 Local Zone

**Local Zone là gì?**
- Phần mở rộng của một AWS Region, đặt gần các trung tâm đông dân
- Mang lại độ trễ chỉ vài mili giây (một chữ số) cho người dùng cuối
- Phù hợp với ứng dụng nhạy cảm về độ trễ

**Ví dụ:** Local Zone ở Los Angeles mở rộng Region `us-west-2`

### 1.5 Wavelength Zone

**Wavelength Zone là gì?**
- Hạ tầng AWS đặt ngay trong mạng 5G của các nhà mạng viễn thông
- Cho độ trễ cực thấp với thiết bị di động và thiết bị biên
- Trường hợp sử dụng: AR/VR, game thời gian thực, xe tự lái

---

## 2. Công Cụ Quản Lý AWS

### 2.1 AWS Management Console

**Giao diện web:**
- Giao diện trực quan, thao tác bằng chuột
- Truy cập tại: https://console.aws.amazon.com
- Phù hợp nhất để: học, khám phá, làm các việc một lần

**Tính năng chính:**
- Tìm kiếm dịch vụ và đánh dấu yêu thích
- Danh sách dịch vụ vừa truy cập
- Resource group
- Bảng theo dõi chi phí và mức sử dụng

### 2.2 AWS Command Line Interface (CLI)

**Công cụ dòng lệnh:**
```bash
# Cài đặt AWS CLI
pip install awscli

# Cấu hình thông tin xác thực
aws configure

# Ví dụ: liệt kê các S3 bucket
aws s3 ls

# Ví dụ: khởi chạy EC2 instance
aws ec2 run-instances --image-id ami-12345678 --instance-type t2.micro
```

**Trường hợp sử dụng:**
- Tự động hoá và viết script
- Thao tác hàng loạt
- Tích hợp vào pipeline CI/CD

### 2.3 AWS SDK (Software Development Kit)

**Ngôn ngữ lập trình được hỗ trợ:**
- Python (Boto3)
- JavaScript/Node.js
- Java
- .NET
- Ruby
- PHP
- Go

**Ví dụ (Python):**
```python
import boto3

# Tạo S3 client
s3 = boto3.client('s3')

# Liệt kê bucket
response = s3.list_buckets()
```

### 2.4 AWS CloudFormation

**Infrastructure as Code (IaC - hạ tầng dưới dạng mã):**
- Định nghĩa hạ tầng bằng template JSON hoặc YAML
- Quản lý phiên bản cho hạ tầng
- Triển khai lặp lại được, kết quả nhất quán
- Tự động rollback khi có lỗi

**Template ví dụ:**
```yaml
Resources:
  MyBucket:
    Type: AWS::S3::Bucket
    Properties:
      BucketName: my-unique-bucket-name
```

### 2.5 AWS CloudShell

**Shell chạy trên trình duyệt:**
- Cài sẵn AWS CLI và các công cụ
- Không cần cài đặt gì
- 1 GB lưu trữ cho mỗi Region
- Tự động xác thực bằng thông tin đăng nhập console của bạn

---

## 3. AWS Well-Architected Framework

### 3.1 Tổng quan

AWS Well-Architected Framework giúp bạn hiểu các thực hành tốt nhất (best practice) để thiết kế và vận hành hệ thống tin cậy, an toàn, hiệu quả và tối ưu chi phí trên cloud.

**6 trụ cột: CROPSS (mẹo nhớ: "CROPS + Security")**

### 3.2 Operational Excellence (Vận hành xuất sắc)

**Nguyên tắc thiết kế:**
- Thực hiện vận hành dưới dạng mã (operations as code)
- Thay đổi thường xuyên, quy mô nhỏ, có thể hoàn tác
- Liên tục cải tiến quy trình vận hành
- Lường trước sự cố
- Học từ các sự cố vận hành

**Dịch vụ chính:**
- AWS CloudFormation
- AWS Config
- AWS CloudTrail
- Amazon CloudWatch

**Câu hỏi cần đặt ra:**
- Bạn xác định ưu tiên vận hành bằng cách nào?
- Bạn thiết kế workload thế nào để vận hành tốt?

### 3.3 Security (Bảo mật)

**Nguyên tắc thiết kế:**
- Xây dựng nền tảng định danh (identity) vững chắc
- Đảm bảo truy vết được mọi hoạt động
- Áp dụng bảo mật ở mọi lớp
- Tự động hoá các best practice bảo mật
- Bảo vệ dữ liệu khi truyền (in transit) và khi lưu trữ (at rest)
- Hạn chế con người tiếp xúc trực tiếp với dữ liệu
- Chuẩn bị sẵn cho sự cố bảo mật

**Dịch vụ chính:**
- AWS IAM
- AWS KMS
- AWS WAF
- AWS Shield
- Amazon GuardDuty

**Câu hỏi cần đặt ra:**
- Bạn vận hành workload một cách an toàn bằng cách nào?
- Bạn quản lý định danh và quyền hạn ra sao?

### 3.4 Reliability (Độ tin cậy)

**Nguyên tắc thiết kế:**
- Tự động phục hồi sau sự cố
- Kiểm thử quy trình phục hồi
- Mở rộng theo chiều ngang (scale horizontally)
- Không đoán mò dung lượng cần thiết
- Quản lý thay đổi bằng tự động hoá

**Dịch vụ chính:**
- Amazon Route 53
- Elastic Load Balancing
- Auto Scaling
- Amazon RDS Multi-AZ

**Câu hỏi cần đặt ra:**
- Workload được thiết kế thế nào để thích ứng khi nhu cầu thay đổi?
- Workload được triển khai thế nào để chịu được khi một thành phần bị lỗi?

### 3.5 Performance Efficiency (Hiệu quả hiệu năng)

**Nguyên tắc thiết kế:**
- Phổ cập công nghệ tiên tiến (dùng dịch vụ có sẵn thay vì tự xây)
- Vươn ra toàn cầu trong vài phút
- Dùng kiến trúc serverless
- Thử nghiệm thường xuyên hơn
- Chọn công nghệ phù hợp với cách nó hoạt động (mechanical sympathy)

**Dịch vụ chính:**
- AWS Lambda
- Amazon CloudFront
- Amazon ElastiCache
- Amazon RDS Read Replica

**Câu hỏi cần đặt ra:**
- Bạn chọn loại và kích cỡ tài nguyên phù hợp bằng cách nào?
- Bạn giám sát tài nguyên thế nào để đảm bảo hiệu năng?

### 3.6 Cost Optimization (Tối ưu chi phí)

**Nguyên tắc thiết kế:**
- Thực hành quản lý tài chính trên cloud
- Áp dụng mô hình dùng bao nhiêu trả bấy nhiêu
- Đo lường hiệu quả tổng thể
- Ngừng chi tiền cho những việc nặng nhọc không tạo khác biệt
- Phân tích và phân bổ chi phí

**Dịch vụ chính:**
- AWS Cost Explorer
- AWS Budgets
- Reserved Instance
- Savings Plans
- AWS Trusted Advisor

**Câu hỏi cần đặt ra:**
- Bạn kiểm soát việc sử dụng tài nguyên bằng cách nào?
- Bạn theo dõi mức sử dụng và chi phí ra sao?

### 3.7 Sustainability (Bền vững)

**Nguyên tắc thiết kế:**
- Hiểu tác động của mình
- Đặt mục tiêu bền vững
- Tận dụng tối đa tài nguyên
- Đón đầu và áp dụng các dịch vụ mới hiệu quả hơn
- Dùng dịch vụ managed (AWS quản lý)
- Giảm tác động ở phía người dùng (downstream)

**Dịch vụ chính:**
- EC2 Auto Scaling
- Các dịch vụ serverless
- Bộ xử lý AWS Graviton

**Mẹo thi**: 🎯 Thuộc lòng 6 trụ cột. Dùng mẹo nhớ **"CROPSS"** hoặc **"SCROPP"**

---

## 4. Mô Hình Trách Nhiệm Chung (Shared Responsibility Model)

### 4.1 Khái niệm

**"Bảo mật CỦA cloud (OF the cloud) và bảo mật TRONG cloud (IN the cloud)"**

```
┌─────────────────────────────────────────────┐
│          TRÁCH NHIỆM CỦA KHÁCH HÀNG         │
│         "Security IN the Cloud"             │
├─────────────────────────────────────────────┤
│ • Dữ liệu của khách hàng                    │
│ • Platform, ứng dụng, IAM                   │
│ • Hệ điều hành, mạng, firewall              │
│ • Mã hoá và xác thực phía client            │
│ • Mã hoá phía server (file system/dữ liệu)  │
│ • Bảo vệ lưu lượng mạng                     │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│            TRÁCH NHIỆM CỦA AWS              │
│         "Security OF the Cloud"             │
├─────────────────────────────────────────────┤
│ • Phần cứng / hạ tầng toàn cầu AWS          │
│ • Region, AZ, Edge Location                 │
│ • Compute, storage, database, mạng          │
│ • Phần mềm (hypervisor, host OS)            │
│ • An ninh vật lý của data center            │
└─────────────────────────────────────────────┘
```

### 4.2 Ví dụ theo loại dịch vụ

**IaaS (EC2):**
- **AWS**: phần cứng vật lý, hypervisor
- **Khách hàng**: vá hệ điều hành, security group, mã hoá dữ liệu

**PaaS (RDS):**
- **AWS**: vá hệ điều hành, vá database, sao lưu
- **Khách hàng**: thông tin đăng nhập database, quyền truy cập mạng, mã hoá dữ liệu

**SaaS (S3):**
- **AWS**: hạ tầng, phần mềm, an ninh vật lý
- **Khách hàng**: phân loại dữ liệu, bucket policy, mã hoá

**Mẹo thi**: 🎯 Nếu bạn cấu hình được nó, bạn chịu trách nhiệm về nó!

---

## 5. Quản Lý Tài Khoản AWS

### 5.1 Cơ bản về tài khoản AWS

**Root user:**
- Được tạo cùng lúc với tài khoản AWS
- Có toàn quyền trên mọi tài nguyên
- **TUYỆT ĐỐI KHÔNG dùng cho công việc hằng ngày**
- Bật MFA ngay lập tức

**Best practice:**
- ✅ Tạo IAM user cho công việc hằng ngày
- ✅ Bật MFA cho tài khoản root
- ✅ Dùng mật khẩu mạnh
- ✅ Không chia sẻ thông tin đăng nhập root
- ✅ Xoá access key của root

### 5.2 AWS Organizations

**AWS Organizations là gì?**
- **Quản lý tập trung nhiều tài khoản AWS**
- Gộp hoá đơn (consolidated billing) cho mọi tài khoản
- Cấu trúc tài khoản phân cấp bằng Organizational Unit (OU)
- Tự động hoá việc tạo tài khoản
- Áp dụng policy trên nhiều tài khoản

**Lợi ích chính:**
- ✅ **Consolidated Billing**: một phương thức thanh toán, được giảm giá theo khối lượng
- ✅ **Quản lý tập trung**: kiểm soát quyền truy cập và chính sách bảo mật
- ✅ **Service Control Policy (SCP)**: đặt rào chắn quyền hạn (guardrail)
- ✅ **Tự động hoá tài khoản**: tạo tài khoản bằng lập trình
- ✅ **Phân bổ chi phí**: theo dõi chi phí theo tag trên nhiều tài khoản

#### Cấu trúc AWS Organizations

```
Root (Organization)
│
├── Management Account (tài khoản quản lý, trước gọi là Master)
│   └── Trả mọi chi phí, có toàn quyền quản trị
│
├── Production OU
│   ├── Prod-App Account
│   ├── Prod-DB Account
│   └── Prod-Network Account
│
├── Development OU
│   ├── Dev Account 1
│   ├── Dev Account 2
│   └── Test Account
│
├── Security OU
│   ├── Security Audit Account
│   └── Log Archive Account
│
└── Sandbox OU
    ├── Sandbox 1
    └── Sandbox 2
```

**Best practice với Organizational Unit (OU):**
- Nhóm tài khoản theo chức năng (Production, Development, Security)
- Có thể lồng OU sâu tối đa 5 cấp
- Áp dụng policy khác nhau cho từng OU
- Đặt tên rõ nghĩa để dễ quản lý

#### Service Control Policy (SCP)

**SCP là gì?**
- Policy dạng JSON định nghĩa **quyền tối đa** của tài khoản
- Đóng vai trò **rào chắn** (không cấp quyền, chỉ giới hạn)
- Áp dụng ở: Root của Organization, OU, hoặc từng tài khoản
- Được kế thừa xuống theo cây OU

**Quy tắc quan trọng của SCP:**
- ❌ SCP **KHÔNG** ảnh hưởng tới Management Account
- ❌ SCP **KHÔNG** cấp quyền (chỉ hạn chế)
- ✅ SCP đè lên IAM policy trong các member account
- ✅ Quyền thực tế = quyền IAM VÀ quyền SCP cho phép

**SCP ví dụ 1: Từ chối mọi truy cập ngoài một Region**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "DenyAllOutsideUSEast1",
      "Effect": "Deny",
      "Action": "*",
      "Resource": "*",
      "Condition": {
        "StringNotEquals": {
          "aws:RequestedRegion": "us-east-1"
        }
      }
    }
  ]
}
```

**SCP ví dụ 2: Bắt buộc mã hoá EBS volume**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "DenyUnencryptedEBS",
      "Effect": "Deny",
      "Action": [
        "ec2:CreateVolume",
        "ec2:RunInstances"
      ],
      "Resource": "*",
      "Condition": {
        "Bool": {
          "ec2:Encrypted": "false"
        }
      }
    }
  ]
}
```

**SCP ví dụ 3: Ngăn tài khoản rời khỏi Organization**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Deny",
      "Action": "organizations:LeaveOrganization",
      "Resource": "*"
    }
  ]
}
```

**Trường hợp dùng SCP phổ biến:**
- Chỉ cho dùng dịch vụ ở một số Region (chủ quyền dữ liệu)
- Bắt buộc mã hoá
- Ngăn xoá log CloudTrail
- Chỉ cho dùng các loại instance đã được duyệt
- Cấm S3 bucket công khai
- Ngăn rời khỏi Organization

**Logic đánh giá SCP:**
```
Người dùng thực hiện một hành động
    ↓
SCP có Deny tường minh? → CÓ → ❌ TỪ CHỐI
    ↓ KHÔNG
SCP có Allow tường minh? → CÓ → Kiểm tra IAM policy
    ↓ KHÔNG                              ↓
❌ TỪ CHỐI (ngầm định)          IAM có Allow? → CÓ → ✅ CHO PHÉP
                                         ↓ KHÔNG
                                     ❌ TỪ CHỐI
```

**Mẹo thi**: 🎯 Nhớ rằng SCP ảnh hưởng tới MỌI user và role trong member account, nhưng KHÔNG ảnh hưởng tới management account!

#### AWS Control Tower

**AWS Control Tower là gì?**
- **Cách đơn giản để thiết lập và quản trị môi trường AWS nhiều tài khoản**
- Xây trên nền AWS Organizations
- Cấp tài khoản tự động
- Guardrail cấu hình sẵn (SCP + Config rule)
- Dashboard giám sát tuân thủ

**Tính năng chính:**
- **Landing Zone**: nền tảng nhiều tài khoản theo chuẩn Well-Architected
- **Guardrail**: ngăn chặn (SCP) và phát hiện (Config rule)
- **Account Factory**: tự động cấp tài khoản
- **Dashboard**: theo dõi và kiểm tra tuân thủ tập trung

**Guardrail của Control Tower:**

**Guardrail bắt buộc** (luôn được áp dụng):
- Cấm thay đổi cấu hình CloudTrail
- Cấm xoá kho lưu log
- Bật CloudTrail ở mọi Region
- Bật MFA cho root user

**Guardrail rất nên dùng (strongly recommended):**
- Bật mã hoá cho EBS volume
- Cấm đọc/ghi công khai trên S3 bucket
- Bật AWS Config ở mọi Region

**Guardrail tuỳ chọn (elective):**
- Giới hạn loại EC2 instance
- Cấm kết nối Internet từ VPC
- Bắt buộc gắn tag cho tài nguyên

**So sánh Control Tower và Organizations:**
| Tính năng | Organizations | Control Tower |
|-----------|---------------|---------------|
| Độ phức tạp khi thiết lập | Thủ công | Tự động |
| Guardrail | SCP tự viết | Có sẵn + tuỳ biến |
| Cấp tài khoản | Thủ công | Account Factory |
| Dashboard tuân thủ | Không | Có |
| Trường hợp dùng | Toàn quyền kiểm soát | Thiết lập nhanh theo best practice |

**Khi nào dùng:**
- **Control Tower**: cần thiết lập nhanh, có quản trị ngay từ đầu, đội ít kinh nghiệm AWS
- **Organizations**: cần linh hoạt tối đa, policy riêng, đội đã có kinh nghiệm

#### AWS Resource Access Manager (RAM)

**AWS RAM là gì?**
- **Chia sẻ tài nguyên AWS giữa các tài khoản** mà không cần nhân bản
- Chia sẻ trong Organization hoặc với tài khoản cụ thể
- Không tính thêm phí khi dùng RAM
- Quản lý tài nguyên tập trung

**Tài nguyên chia sẻ được:**
- **VPC Subnet**: chia sẻ subnet cho tài khoản khác (trường hợp phổ biến)
- **Transit Gateway**: chia sẻ transit gateway attachment
- **Route 53 Resolver**: chia sẻ quy tắc phân giải DNS
- **License Manager**: chia sẻ license phần mềm
- **Aurora DB Cluster**: chia sẻ Aurora DB cluster
- **Resource Group**: chia sẻ resource group
- **Capacity Reservation**: chia sẻ capacity reservation của EC2
- **Dedicated Host**: chia sẻ dedicated host
- **Prefix List**: chia sẻ managed prefix list

**Trường hợp phổ biến: chia sẻ VPC subnet**
```
Account A (tài khoản mạng)
└── VPC (10.0.0.0/16)
    ├── Private Subnet 1 (chia sẻ qua RAM)
    └── Private Subnet 2 (chia sẻ qua RAM)
        ↓
        RAM Resource Share
        ↓
Account B (tài khoản ứng dụng)
└── Khởi chạy EC2 instance vào subnet của Account A
    (nhưng instance thuộc sở hữu của Account B)
```

**Lợi ích của chia sẻ subnet:**
- ✅ Quản lý mạng tập trung
- ✅ Giảm số lượng VPC
- ✅ Đơn giản hoá kiến trúc mạng
- ✅ Giảm công vận hành
- ✅ Dùng địa chỉ IP hiệu quả

**Quy trình chia sẻ bằng RAM:**
1. Chủ tài nguyên tạo một resource share
2. Chỉ định tài nguyên cần chia sẻ
3. Chỉ định tài khoản/OU được truy cập
4. Bên nhận chấp nhận lời mời (nếu ở ngoài Organization)
5. Bên nhận dùng được tài nguyên (nhưng không sửa hay xoá)

**Mẹo thi**: 🎯 RAM thường xuất hiện trong tình huống chia sẻ VPC subnet để quản lý mạng tập trung!

#### Consolidated Billing (Gộp hoá đơn)

**Cách hoạt động:**
- Một phương thức thanh toán cho mọi tài khoản trong Organization
- Management account trả toàn bộ chi phí
- Member account không đổi được cài đặt thanh toán
- Mức sử dụng được cộng dồn để hưởng giảm giá theo khối lượng

**Lợi ích giảm giá theo khối lượng:**
```
Account 1: dùng 500 GB S3
Account 2: dùng 800 GB S3
Account 3: dùng 700 GB S3
Tổng: 2.000 GB → được áp dụng bậc giá cho khối lượng lớn hơn
```

**Cost Allocation Tag (tag phân bổ chi phí):**
- Gắn tag cho tài nguyên trên các tài khoản
- Theo dõi chi phí theo dự án, phòng ban, môi trường
- Tạo báo cáo chi phí chi tiết
- Ví dụ: `Project:WebApp`, `Environment:Production`, `CostCenter:Engineering`

### 5.3 Thanh toán và quản lý chi phí

**Dịch vụ chính:**
- **AWS Budgets**: đặt ngân sách và cảnh báo
- **Cost Explorer**: trực quan hoá và phân tích chi phí
- **Cost and Usage Report**: dữ liệu chi phí chi tiết
- **AWS Cost Anomaly Detection**: cảnh báo chi phí bất thường bằng machine learning

**Free Tier:**
- Miễn phí 12 tháng cho nhiều dịch vụ
- Dịch vụ luôn miễn phí (Lambda, DynamoDB trong hạn mức)
- Dùng thử (miễn phí ngắn hạn)

---

## 6. Các Nhóm Dịch Vụ AWS

### 6.1 Compute (Tính toán)

- **EC2**: máy chủ ảo
- **Lambda**: hàm serverless
- **ECS/EKS**: container
- **Elastic Beanstalk**: PaaS

### 6.2 Storage (Lưu trữ)

- **S3**: lưu trữ đối tượng (object storage)
- **EBS**: lưu trữ khối (block storage) cho EC2
- **EFS**: lưu trữ file
- **Glacier**: lưu trữ dài hạn (archive)

### 6.3 Database (Cơ sở dữ liệu)

- **RDS**: cơ sở dữ liệu quan hệ managed
- **DynamoDB**: cơ sở dữ liệu NoSQL
- **Aurora**: cơ sở dữ liệu quan hệ hiệu năng cao
- **Redshift**: kho dữ liệu (data warehouse)

### 6.4 Networking (Mạng)

- **VPC**: mạng ảo
- **Route 53**: dịch vụ DNS
- **CloudFront**: CDN
- **Direct Connect**: kết nối riêng

### 6.5 Security & Identity (Bảo mật và định danh)

- **IAM**: quản lý định danh và truy cập
- **KMS**: quản lý khoá mã hoá
- **WAF**: firewall cho ứng dụng web
- **GuardDuty**: phát hiện mối đe doạ

### 6.6 Management & Monitoring (Quản lý và giám sát)

- **CloudWatch**: giám sát và log
- **CloudTrail**: kiểm toán lời gọi API
- **Config**: kiểm kê tài nguyên và tuân thủ
- **Systems Manager**: trung tâm vận hành

---

## 🎯 Mẹo Thi

### Phải thuộc trước khi thi

1. **Region và AZ:**
   - Mỗi Region có tối thiểu 3 AZ
   - Triển khai trên nhiều AZ để có HA
   - Chọn Region theo: compliance, độ trễ, chi phí, dịch vụ

2. **Well-Architected Framework:**
   - Thuộc cả 6 trụ cột: CROPSS
   - Hiểu các nguyên tắc thiết kế
   - Biết dịch vụ chính của từng trụ cột

3. **Trách nhiệm chung:**
   - AWS = bảo mật CỦA cloud
   - Khách hàng = bảo mật TRONG cloud
   - Thay đổi theo loại dịch vụ (IaaS, PaaS, SaaS)

4. **Công cụ quản lý:**
   - Console = giao diện đồ hoạ
   - CLI = tự động hoá
   - SDK = lập trình
   - CloudFormation = Infrastructure as Code

### Tình huống thi thường gặp

Đề thi thật bằng tiếng Anh, nên câu tình huống được giữ nguyên kèm bản dịch.

**Tình huống 1**: *"A company needs to ensure their application remains available even if an entire data center fails."*
(Công ty cần ứng dụng vẫn hoạt động ngay cả khi cả một data center gặp sự cố.)
- **Đáp án**: triển khai trên nhiều Availability Zone

**Tình huống 2**: *"Who is responsible for patching the operating system on an EC2 instance?"*
(Ai chịu trách nhiệm vá hệ điều hành trên EC2 instance?)
- **Đáp án**: khách hàng (đây là IaaS, bạn quản lý hệ điều hành)

**Tình huống 3**: *"A company wants to reduce latency for users in Europe accessing content from us-east-1."*
(Công ty muốn giảm độ trễ cho người dùng châu Âu truy cập nội dung từ us-east-1.)
- **Đáp án**: dùng CloudFront (Edge Location)

### Bảng từ khoá trong đề

| Từ khoá trong đề | Nghĩ ngay đến |
|------------------|---------------|
| "High Availability" | Triển khai Multi-AZ |
| "Disaster Recovery" | Multi-Region |
| "Low Latency" | Edge Location, CloudFront |
| "Compliance" | Chọn Region cụ thể |
| "Infrastructure as Code" | CloudFormation |
| "Security OF cloud" | Trách nhiệm của AWS |
| "Security IN cloud" | Trách nhiệm của khách hàng |

---

## 📝 Câu Hỏi Luyện Tập

### Câu Hỏi 1
**Theo mô hình trách nhiệm chung, việc nào sau đây là trách nhiệm của AWS?**

A) Vá hệ điều hành trên EC2 instance  
B) Mã hoá dữ liệu lưu trong S3 bucket  
C) An ninh vật lý của data center  
D) Cấu hình security group

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích**: An ninh vật lý của data center là trách nhiệm của AWS ("Security OF the cloud"). Các phương án A, B và D là trách nhiệm của khách hàng ("Security IN the cloud").
</details>

### Câu Hỏi 2
**Một công ty muốn triển khai ứng dụng web sao cho vẫn hoạt động ngay cả khi cả một data center của AWS không dùng được. Họ nên làm gì?**

A) Triển khai ứng dụng ở nhiều Region  
B) Triển khai ứng dụng trên nhiều Availability Zone  
C) Triển khai ứng dụng bằng nhiều Edge Location  
D) Dùng AWS CloudFormation để triển khai

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích**: Triển khai trên nhiều Availability Zone trong một Region giúp ứng dụng vẫn hoạt động khi một AZ (data center) bị lỗi. Multi-Region (A) dành cho khôi phục thảm hoạ giữa các Region. Edge Location (C) dùng để phân phối nội dung. CloudFormation (D) dùng cho Infrastructure as Code.
</details>

### Câu Hỏi 3
**Trụ cột nào của AWS Well-Architected Framework tập trung vào khả năng phục hồi sau sự cố và tự động bổ sung tài nguyên để đáp ứng nhu cầu?**

A) Operational Excellence  
B) Security  
C) Reliability  
D) Performance Efficiency

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích**: Trụ cột Reliability tập trung vào khả năng phục hồi sau sự cố và tự động bổ sung tài nguyên tính toán để đáp ứng nhu cầu.
</details>

### Câu Hỏi 4
**Một AWS Region có tối thiểu bao nhiêu Availability Zone?**

A) 1  
B) 2  
C) 3  
D) 4

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích**: Mỗi AWS Region có tối thiểu 3 Availability Zone, phần lớn có nhiều hơn.
</details>

### Câu Hỏi 5
**Solutions architect cần đảm bảo người dùng ở châu Á truy cập nội dung web tĩnh đặt tại us-east-1 với độ trễ thấp. Nên dùng gì?**

A) Triển khai ứng dụng ở Region ap-southeast-1  
B) Dùng Amazon CloudFront  
C) Tạo một VPC ở châu Á  
D) Dùng geoproximity routing của Route 53

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích**: CloudFront dùng các Edge Location trên toàn cầu để cache nội dung gần người dùng, giảm độ trễ. Với nội dung tĩnh, cách này tiết kiệm hơn triển khai ở nhiều Region (A).
</details>

---

## 🔗 Tài Liệu Bổ Sung

### Tài liệu chính thức của AWS
- [AWS Global Infrastructure](https://aws.amazon.com/about-aws/global-infrastructure/)
- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/)
- [Shared Responsibility Model](https://aws.amazon.com/compliance/shared-responsibility-model/)
- [AWS Management Console](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/getting-started.html)

### Bài thực hành
1. **Khám phá Region và AZ**: vào console và xác định các Region hiện có
2. **Cài đặt AWS CLI**: cấu hình CLI trên máy của bạn
3. **Tạo CloudFormation stack**: triển khai một S3 bucket đơn giản bằng IaC
4. **Bật MFA**: bật xác thực đa yếu tố cho tài khoản AWS

### Bước tiếp theo
- ✅ Hoàn thành module này
- ➡️ **Tiếp theo**: [Module 02: Identity and Access Management (IAM)](../02-IAM/README.md)
- 📚 **Liên quan**: [Quick Reference](../QUICK-REFERENCE.md) để so sánh các dịch vụ

---

**Tiến độ module**: 🎯 Đã xong phần nền tảng  
**Thời gian học ước tính**: 4-6 giờ  
**Độ khó**: ⭐ Cơ bản

---

[⬅️ Về README chính](../README.md) | [Module tiếp theo: IAM ➡️](../02-IAM/README.md)
