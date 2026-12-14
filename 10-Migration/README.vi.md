# Module 10: Dịch Vụ Di Chuyển Và Truyền Dữ Liệu (Migration & Transfer)

## Tổng Quan
AWS có bộ dịch vụ đầy đủ để đưa ứng dụng, database và dữ liệu lên cloud. Module này trình bày các chiến lược migration, công cụ và best practice khi chuyển workload lên AWS.

## Mục Tiêu Học Tập
- Hiểu 6 R trong chiến lược migration
- Dùng AWS DataSync để truyền dữ liệu
- Di chuyển database bằng AWS Database Migration Service (DMS)
- Theo dõi quá trình migration bằng AWS Migration Hub
- Lập kế hoạch và thực hiện migration lên cloud hiệu quả

---

## 1. Chiến Lược Migration (6 R)

### 6 R trong Migration

1. **Rehost (Lift and Shift - bê nguyên lên)**
   - Chuyển ứng dụng lên AWS y nguyên
   - Cách migration nhanh nhất
   - Dùng AWS Application Migration Service (MGN)
   - Ví dụ: chuyển ứng dụng chạy trên VM sang EC2

2. **Replatform (Lift, Tinker, and Shift - bê lên và chỉnh nhẹ)**
   - Tối ưu một vài điểm cho cloud
   - Không đổi kiến trúc cốt lõi
   - Ví dụ: chuyển database sang RDS thay vì EC2

3. **Repurchase (Drop and Shop - bỏ cái cũ, mua cái mới)**
   - Chuyển sang sản phẩm khác (thường là SaaS)
   - Ví dụ: chuyển CRM sang Salesforce

4. **Refactor/Re-architect (viết lại, thiết kế lại)**
   - Nghĩ lại toàn bộ kiến trúc ứng dụng
   - Dùng tính năng cloud-native
   - Ví dụ: chuyển monolith sang microservices trên ECS/Lambda

5. **Retire (loại bỏ)**
   - Tìm tài sản IT không còn hữu ích
   - Tắt ứng dụng không cần thiết
   - Giảm chi phí và độ phức tạp

6. **Retain (Revisit - giữ lại, xem xét sau)**
   - Giữ ứng dụng ở môi trường nguồn
   - Ứng dụng chưa sẵn sàng để chuyển
   - Lên kế hoạch chuyển sau

---

## 2. AWS DataSync

### AWS DataSync là gì?
- **Dịch vụ truyền dữ liệu tự động**
- Chuyển dữ liệu giữa storage on-premises và AWS
- Truyền dữ liệu giữa các dịch vụ storage của AWS
- Di chuyển dữ liệu an toàn, nhanh, đơn giản

### Tính năng chính
- **Nhanh**: nhanh hơn công cụ mã nguồn mở tới 10 lần
- **Tự động**: lo việc truyền, mã hoá, kiểm tra
- **An toàn**: mã hoá khi truyền bằng TLS
- **Tiết kiệm**: chỉ trả tiền cho dữ liệu được copy

### Kiến trúc DataSync

```
┌─────────────────────┐         ┌──────────────────┐         ┌─────────────────┐
│  On-Premises        │         │   AWS DataSync   │         │  AWS Storage    │
│                     │         │                  │         │                 │
│  - NFS              │◄───────►│  - Agent         │◄───────►│  - S3           │
│  - SMB              │         │  - Task          │         │  - EFS          │
│  - HDFS             │         │  - Scheduling    │         │  - FSx          │
└─────────────────────┘         └──────────────────┘         └─────────────────┘
```

### Trường hợp dùng
1. **Data Migration**: chuyển dữ liệu on-premises lên AWS
2. **Data Replication**: sao chép dữ liệu để backup/DR
3. **Quy trình xử lý dữ liệu**: truyền dữ liệu đi xử lý
4. **Lưu trữ dữ liệu lạnh**: đưa dữ liệu ít truy cập sang S3 Glacier

### Hệ thống storage được hỗ trợ

**Nguồn:**
- NFS share (Network File System)
- SMB share (Server Message Block)
- HDFS (Hadoop Distributed File System)
- Object storage tự quản lý
- AWS Snowcone
- Amazon S3
- Amazon EFS
- Amazon FSx for Windows File Server
- Amazon FSx for Lustre
- Amazon FSx for OpenZFS
- Amazon FSx for NetApp ONTAP

**Đích:**
- Amazon S3 (mọi storage class)
- Amazon EFS
- Amazon FSx for Windows File Server
- Amazon FSx for Lustre
- Amazon FSx for OpenZFS
- Amazon FSx for NetApp ONTAP

### DataSync Agent
- **Máy ảo** triển khai on-premises hoặc trên cloud
- Kết nối tới hệ thống storage của bạn
- Trao đổi với dịch vụ AWS DataSync
- Tải từ AWS Console dưới dạng image VMware, Hyper-V hoặc KVM

### Tạo một DataSync Task

**Bước 1: triển khai Agent**
```bash
# Agent installed on-premises as VM
# Agent activated through AWS Console
```

**Bước 2: cấu hình nguồn và đích**
- Source location: server NFS/SMB on-premises
- Destination location: S3, EFS, FSx

**Bước 3: cấu hình task**
- Tuỳ chọn kiểm tra dữ liệu
- Giới hạn băng thông
- Lọc (mẫu include/exclude)
- Lịch chạy

**Bước 4: chạy và theo dõi**
- Chạy thủ công hoặc theo lịch
- Theo dõi tiến độ trong CloudWatch

### Tính năng của DataSync

**Kiểm tra toàn vẹn dữ liệu:**
- Kiểm tra dữ liệu ở nguồn và đích có nhất quán không
- Xác minh dữ liệu sau khi truyền

**Quản lý băng thông:**
- Giới hạn băng thông để không ảnh hưởng mạng
- Đặt giới hạn cho từng task

**Lọc:**
```bash
# Include only specific file patterns
Include: *.log, *.txt

# Exclude directories
Exclude: /temp/*, /cache/*
```

**Lập lịch:**
- Hằng giờ, hằng ngày, hằng tuần hoặc tự đặt
- Truyền định kỳ tự động

### Giá
- **Theo GB truyền**: $0.0125 mỗi GB
- Không phí trả trước hay license phần mềm
- Không tính phí dữ liệu truyền trong cùng Region AWS

### Mẹo Thi
✅ **DataSync và Snow Family**
   - DataSync: truyền thường xuyên, định kỳ qua mạng
   - Snow Family: chuyển lượng lớn một lần, hoặc băng thông hạn chế

✅ **DataSync và S3 Transfer Acceleration**
   - DataSync: từ file system (NFS, SMB) lên AWS
   - S3 Transfer Acceleration: upload thẳng lên S3

✅ **DataSync và Storage Gateway**
   - DataSync: di chuyển và truyền dữ liệu
   - Storage Gateway: lưu trữ hybrid cloud có cache tại chỗ

---

## 3. AWS Database Migration Service (DMS)

### AWS DMS là gì?
- **Dịch vụ di chuyển database được quản lý**
- Đưa database lên AWS nhanh và an toàn
- Database nguồn vẫn hoạt động trong lúc migration
- Hỗ trợ migration đồng nhất và không đồng nhất

### Tính năng chính
- **Downtime tối thiểu**: database nguồn vẫn chạy
- **Sao chép dữ liệu liên tục**: giữ các database đồng bộ
- **Hỗ trợ nhiều database**: hơn 20 engine
- **Chi phí thấp**: chỉ trả cho compute và nơi lưu log

### Kiến trúc DMS

```
┌─────────────────────────────────────────────────────────────┐
│                     AWS DMS Process                         │
│                                                             │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────┐ │
│  │   Source     │─────►│ Replication  │─────►│  Target  │ │
│  │   Database   │      │   Instance   │      │ Database │ │
│  │              │      │   (EC2)      │      │          │ │
│  └──────────────┘      └──────────────┘      └──────────┘ │
│                              │                             │
│                              ▼                             │
│                        ┌──────────┐                        │
│                        │ DMS Task │                        │
│                        └──────────┘                        │
└─────────────────────────────────────────────────────────────┘
```

### Loại migration

**1. Homogeneous Migration (đồng nhất)**
- Cùng database engine (Oracle → Oracle)
- Nguồn và đích cùng loại
- Chuyển schema và dữ liệu đơn giản

**2. Heterogeneous Migration (không đồng nhất)**
- Khác database engine (Oracle → PostgreSQL)
- Cần AWS Schema Conversion Tool (SCT)
- Phức tạp hơn, phải chuyển đổi schema

### Database được hỗ trợ

**Database nguồn:**
- Oracle
- Microsoft SQL Server
- MySQL
- MariaDB
- PostgreSQL
- MongoDB
- SAP ASE
- IBM Db2
- Azure SQL Database
- Amazon RDS
- Amazon Aurora
- Amazon S3
- Amazon DocumentDB

**Database đích:**
- Oracle
- Microsoft SQL Server
- MySQL
- MariaDB
- PostgreSQL
- Amazon RDS
- Amazon Aurora
- Amazon Redshift
- Amazon DynamoDB
- Amazon S3
- Amazon OpenSearch
- Amazon Kinesis Data Streams
- Amazon DocumentDB
- Amazon Neptune
- Redis

### Thành phần của DMS

**1. Replication Instance**
- EC2 instance chạy các DMS task
- Thực hiện việc di chuyển dữ liệu
- Chọn kích thước theo workload và lượng dữ liệu

**2. Endpoint**
- Source endpoint: kết nối tới database nguồn
- Target endpoint: kết nối tới database đích
- Cấu hình thông tin kết nối và đăng nhập

**3. Replication Task**
- Xác định chuyển bảng nào
- Cấu hình loại migration
- Đặt rule biến đổi

### Loại migration task

**1. Full Load (chuyển dữ liệu hiện có)**
- Chuyển toàn bộ dữ liệu một lần
- Chụp database nguồn rồi nạp vào đích
- Phù hợp dữ liệu tĩnh hoặc lần nạp đầu

**2. CDC (Change Data Capture)**
- Sao chép các thay đổi đang diễn ra
- Bắt thay đổi sau full load
- Giữ nguồn và đích đồng bộ

**3. Full Load + CDC**
- Full load ban đầu rồi sao chép liên tục
- Mẫu migration phổ biến nhất
- Giảm downtime tối đa

### AWS Schema Conversion Tool (SCT)

**Mục đích:**
- Chuyển schema từ engine này sang engine khác
- Phục vụ migration không đồng nhất
- Chuyển đổi stored procedure, function, view

**Trường hợp dùng:**
- Oracle → PostgreSQL
- SQL Server → MySQL
- Oracle → Amazon Aurora

**Quy trình:**
```
1. Kết nối tới database nguồn
2. Phân tích và đánh giá độ tương thích
3. Tự động chuyển đổi schema
4. Sửa tay phần code không tương thích
5. Áp schema vào database đích
6. Dùng DMS để chuyển dữ liệu
```

**Assessment Report (báo cáo đánh giá):**
- Chỉ ra phần nào chuyển tự động được
- Nêu rõ phần cần sửa tay
- Ước lượng độ phức tạp

### Cấu hình DMS Task

**Table Mapping:**
```json
{
  "rules": [
    {
      "rule-type": "selection",
      "rule-id": "1",
      "rule-name": "include-all-tables",
      "object-locator": {
        "schema-name": "myschema",
        "table-name": "%"
      },
      "rule-action": "include"
    }
  ]
}
```

**Transformation Rule:**
```json
{
  "rule-type": "transformation",
  "rule-id": "2",
  "rule-name": "rename-schema",
  "rule-action": "rename",
  "rule-target": "schema",
  "object-locator": {
    "schema-name": "myschema"
  },
  "value": "newschema"
}
```

### Triển khai Multi-AZ
- Sẵn sàng cao cho replication instance
- Tự động failover
- Sao chép đồng bộ sang standby
- Dùng cho migration production

### Giám sát DMS
- **CloudWatch Metrics**: CPU, bộ nhớ, đĩa
- **Task Log**: log migration chi tiết
- **Table Statistics**: số dòng, lỗi
- **Validation**: so sánh dữ liệu nguồn và đích

### Best Practice

1. **Chọn đúng cỡ Replication Instance**
   - T3 để thử nghiệm
   - C5 cho migration production
   - R5 cho bảng lớn

2. **Dùng Multi-AZ cho Production**
   - Sẵn sàng cao
   - Downtime tối thiểu

3. **Bật Validation**
   - Xác minh tính toàn vẹn dữ liệu
   - Phát hiện sai lệch

4. **Tối ưu hiệu năng**
   - Nạp song song với bảng lớn
   - Dùng batch apply để tăng throughput
   - Tối ưu LOB (Large Object)

5. **Thử trước khi làm thật**
   - Chạy thử migration
   - Kiểm tra dữ liệu và hiệu năng
   - Lên kế hoạch cutover

### Giá
- **Replication Instance**: tính theo giờ tuỳ loại instance
- **Storage**: $0.115 mỗi GB-tháng cho change log
- **Data Transfer**: theo giá truyền dữ liệu thông thường

### Mẹo Thi
✅ **DMS cho sao chép liên tục**: sao chép dữ liệu liên tục bằng CDC

✅ **SCT cho migration không đồng nhất**: khác engine thì cần Schema Conversion Tool

✅ **Multi-AZ cho production**: sẵn sàng cao cho migration quan trọng

✅ **Snowball + DMS**: dùng Snowball Edge nạp khối dữ liệu lớn ban đầu, sau đó DMS chạy CDC

---

## 4. AWS Migration Hub

### AWS Migration Hub là gì?
- **Một nơi duy nhất để theo dõi migration**
- Dashboard tập trung về tiến độ
- Tích hợp công cụ migration của AWS và đối tác
- Dịch vụ miễn phí (chỉ trả cho công cụ bên dưới)

### Tính năng chính
- **Theo dõi migration ứng dụng**: giám sát server và database
- **Trực quan hoá tiến độ**: một góc nhìn chung cho các công cụ
- **Tích hợp**: làm việc với CloudEndure, DMS, Server Migration Service
- **Gom nhóm**: tổ chức server thành ứng dụng

### Kiến trúc Migration Hub

```
┌──────────────────────────────────────────────────────────────┐
│              AWS Migration Hub Console                       │
│                                                              │
│  ┌────────────┐  ┌────────────┐  ┌─────────────────────┐   │
│  │ Application│  │  Server    │  │   Migration Status  │   │
│  │  Grouping  │  │ Discovery  │  │    Dashboard        │   │
│  └────────────┘  └────────────┘  └─────────────────────┘   │
└──────────────────────────────────────────────────────────────┘
           │                 │                    │
           ▼                 ▼                    ▼
    ┌────────────┐    ┌─────────────┐    ┌──────────────┐
    │    DMS     │    │   Server    │    │  CloudEndure │
    │            │    │  Migration  │    │   Migration  │
    └────────────┘    │   Service   │    └──────────────┘
                      └─────────────┘
```

### Thành phần cốt lõi

**1. Application Discovery**
- Phát hiện server on-premises
- Hiểu các phụ thuộc
- Gom server thành ứng dụng

**2. Tích hợp công cụ migration**
- AWS Application Migration Service (MGN)
- AWS Database Migration Service (DMS)
- AWS Server Migration Service (SMS)
- Công cụ của đối tác (CloudEndure, ATADATA...)

**3. Theo dõi migration**
- Trạng thái theo từng server
- Trạng thái theo từng ứng dụng
- Theo dõi mốc thời gian và tiến độ

### AWS Application Discovery Service

**Mục đích:**
- Lập kế hoạch migration bằng cách thu thập dữ liệu về hạ tầng on-premises
- Phát hiện server, VM và ứng dụng

**Kiểu phát hiện:**

**Agentless Discovery (VMware vCenter)**
- Thông tin VM (CPU, bộ nhớ, đĩa)
- Không phải cài phần mềm
- Chỉ cho môi trường VMware

**Agent-based Discovery**
- Thông tin chi tiết (tiến trình, kết nối mạng)
- Cài AWS Discovery Agent trên server
- Dùng được cho cả server vật lý và ảo

**Dữ liệu thu thập:**
- Cấu hình server (CPU, bộ nhớ, đĩa)
- Phụ thuộc và kết nối mạng
- Tiến trình đang chạy và dữ liệu hiệu năng
- Mức sử dụng tài nguyên theo thời gian

### Migration Hub Strategy Recommendations

**Mục đích:**
- Tự động đề xuất chiến lược migration
- Phân tích danh mục ứng dụng
- Đề xuất chiến lược 6 R phù hợp nhất

**Tính năng:**
- Đánh giá mức sẵn sàng để migration
- Đề xuất mẫu migration (rehost, replatform...)
- Ước lượng công sức và chi phí
- Xếp thứ tự ưu tiên ứng dụng

### Thiết lập Migration Hub

**Bước 1: chọn Home Region**
- Chọn một home region cho Migration Hub
- Mọi dữ liệu migration lưu ở Region này

**Bước 2: kết nối công cụ migration**
- Cấp quyền cho công cụ gửi dữ liệu về Migration Hub
- Cấu hình DMS, MGN hoặc SMS

**Bước 3: gom nhóm ứng dụng**
- Tạo application group
- Thêm server và database vào nhóm

**Bước 4: theo dõi tiến độ**
- Giám sát trạng thái migration
- Xem cập nhật từ các công cụ đã tích hợp

### Gom Nhóm Ứng Dụng

**Vì sao phải gom nhóm?**
- Theo dõi các tài nguyên liên quan cùng nhau
- Hiểu phụ thuộc của ứng dụng
- Phối hợp chuyển trọn cả ứng dụng

**Ví dụ một application group:**
```
Ứng dụng: website thương mại điện tử
├── Web Server (3 instance)
├── Application Server (2 instance)
├── Database Server (MySQL)
└── Cache Server (Redis)
```

### Theo Dõi Trạng Thái Migration

**Trạng thái server:**
- Not Started (chưa bắt đầu)
- In Progress (đang làm)
- Completed (hoàn tất)
- Failed (thất bại)

**Các giai đoạn migration:**
1. **Discovery**: xác định và đánh giá server
2. **Planning**: gom nhóm và lập kế hoạch
3. **Migration**: thực hiện bằng công cụ
4. **Validation**: xác nhận đã chuyển thành công

### AWS Server Migration Service (SMS) - đời cũ

**Lưu ý:** đang được thay bằng AWS Application Migration Service (MGN)

**Tính năng:**
- Tự động chuyển VM lên AWS
- Sao chép tăng dần (incremental)
- Đặt lịch khung giờ migration
- Downtime tối thiểu

### AWS Application Migration Service (MGN)

**Mục đích:**
- Migration kiểu lift-and-shift (Rehost)
- Thay thế CloudEndure và SMS
- Tự động chuyển đổi hạ tầng

**Cách hoạt động:**
```
1. Cài AWS Replication Agent lên server nguồn
2. Sao chép liên tục ở mức block lên AWS
3. Khởi chạy instance thử nghiệm để kiểm tra
4. Cutover sang instance production
5. Tắt bỏ server nguồn
```

**Tính năng chính:**
- Sao chép dữ liệu liên tục
- Thử nghiệm không làm gián đoạn
- Phục hồi về một thời điểm
- Điều phối tự động

**Trường hợp dùng:**
- Migration lift-and-shift quy mô lớn
- Khôi phục thảm hoạ
- Phát triển và kiểm thử trên cloud

### Tích hợp với dịch vụ AWS khác

**AWS CloudFormation:**
- Infrastructure as code cho tài nguyên đã chuyển
- Triển khai theo template

**AWS Systems Manager:**
- Quản lý instance đã chuyển
- Vá lỗi và tự động hoá

**Amazon CloudWatch:**
- Giám sát hiệu năng migration
- Đặt alarm cho các task migration

### Best Practice

1. **Bắt đầu bằng Discovery**
   - Dùng Application Discovery Service
   - Hiểu phụ thuộc trước khi chuyển

2. **Gom tài nguyên liên quan**
   - Tạo application group
   - Chuyển trọn cả ứng dụng

3. **Chọn đúng công cụ**
   - DMS cho database
   - MGN cho server (lift-and-shift)
   - DataSync cho file system

4. **Kiểm thử trước khi cutover**
   - Kiểm tra trên môi trường thử
   - Test hiệu năng
   - Test chức năng ứng dụng

5. **Theo dõi tiến độ**
   - Dùng dashboard Migration Hub
   - Theo dõi phần trăm hoàn thành
   - Xử lý vấn đề kịp thời

### Giá của Migration Hub
- **Dịch vụ miễn phí**
- Chỉ trả cho công cụ migration bên dưới
- Không tính thêm phí theo dõi và giám sát

### Mẹo Thi
✅ **Theo dõi tập trung**: Migration Hub cho một dashboard chung cho mọi migration

✅ **Application Discovery Service**: phát hiện server và phụ thuộc trước khi chuyển

✅ **Tích hợp**: làm việc với DMS, MGN và công cụ đối tác

✅ **Gom nhóm ứng dụng**: gom server và database theo ứng dụng

✅ **Strategy Recommendations**: tự động đề xuất chiến lược theo 6 R

---

## 5. Các Dịch Vụ Migration Khác

### AWS Transfer Family
- **Dịch vụ truyền file được quản lý**
- Hỗ trợ giao thức SFTP, FTPS, FTP, AS2
- Truyền file thẳng vào S3 hoặc EFS
- Không phải quản lý hạ tầng

**Trường hợp dùng:**
- Thay hệ thống truyền file cũ
- Chia sẻ file với đối tác
- Nạp dữ liệu vào data lake

### AWS Snow Family

**AWS Snowcone**
- Thiết bị nhỏ, cầm tay, cho edge computing và truyền dữ liệu
- 8 TB dung lượng dùng được
- Dùng cho edge computing và truyền dữ liệu
- Chạy được EC2 instance và Lambda function

**AWS Snowball Edge**
- 80 TB hoặc 210 TB dung lượng dùng được
- Có năng lực tính toán (EC2, Lambda)
- Hai bản Storage Optimized và Compute Optimized
- Cho migration dữ liệu lớn và edge computing

**AWS Snowmobile**
- Truyền dữ liệu quy mô exabyte
- 100 PB mỗi Snowmobile
- Xe tải thật cho migration cực lớn
- Cho việc chuyển cả datacenter

**Khi nào dùng:**
- Băng thông hạn chế
- Dữ liệu lớn (> 10 TB)
- Migration một lần
- Cần truyền dữ liệu an toàn

### AWS Application Discovery Service
- Đã trình bày trong phần Migration Hub
- Phát hiện hạ tầng on-premises
- Phát hiện kiểu agentless hoặc agent-based

### AWS Migration Evaluator
- **Đánh giá hạ tầng on-premises**
- Dựng business case cho việc lên cloud
- Phân tích chi phí và hiệu năng
- Trước đây là TSO Logic

**Tính năng:**
- Nắm nhanh hiện trạng
- Dự báo chi phí trên AWS
- Khuyến nghị right-sizing
- Phân tích ROI

### AWS Mainframe Modernization
- Di chuyển và hiện đại hoá ứng dụng mainframe
- Tự động refactor hoặc replatform
- Môi trường runtime được quản lý
- Hỗ trợ COBOL, PL/I, JCL

---

## 6. Best Practice Khi Migration

### Các giai đoạn migration

**1. Assess (đánh giá)**
- Khảo sát hạ tầng hiện tại
- Xác định phụ thuộc
- Dựng business case
- Ước lượng chi phí

**2. Mobilize (chuẩn bị)**
- Lập kế hoạch migration
- Dựng landing zone
- Lập đội migration
- Kế hoạch bảo mật và tuân thủ

**3. Migrate & Modernize (chuyển và hiện đại hoá)**
- Thực hiện bằng công cụ phù hợp
- Xác minh và kiểm thử
- Tối ưu và hiện đại hoá
- Tắt bỏ tài nguyên on-premises

### AWS Cloud Adoption Framework (CAF)

**6 góc nhìn (perspective):**

**Business (kinh doanh):**
- Gắn IT với mục tiêu kinh doanh
- Dựng business case
- Chứng minh ROI

**People (con người):**
- Đào tạo và thay đổi tổ chức
- Phát triển kỹ năng
- Quản lý thay đổi

**Governance (quản trị):**
- Mô hình quản trị cloud
- Quản lý chi phí
- Quản lý rủi ro

**Platform (nền tảng):**
- Thiết kế kiến trúc
- Dựng landing zone
- Năng lực cloud-native

**Security (bảo mật):**
- Quản lý định danh và truy cập
- Bảo vệ dữ liệu
- Tuân thủ

**Operations (vận hành):**
- Giám sát và ghi log
- Quản lý sự cố
- Duy trì hoạt động kinh doanh

### Bảo mật trong quá trình migration

1. **Mã hoá khi truyền**: TLS/SSL
2. **Mã hoá khi lưu trữ**: mã hoá dữ liệu trên storage AWS
3. **IAM Policy**: quyền tối thiểu
4. **VPN/Direct Connect**: kết nối mạng an toàn
5. **Tuân thủ**: giữ tuân thủ trong suốt migration

### Tối ưu hiệu năng

1. **Tối ưu mạng**
   - Dùng AWS Direct Connect khi truyền lượng lớn
   - Bật Multi-Part Upload cho S3
   - Dùng DataSync để đạt hiệu năng tốt

2. **Xử lý song song**
   - Chuyển nhiều server cùng lúc
   - Nạp bảng song song trong DMS

3. **Nén**
   - Nén dữ liệu trước khi truyền
   - Giảm thời gian và chi phí truyền

---

## 7. Tổng Hợp Mẹo Thi

### Khái niệm cần nhớ

✅ **6 R của Migration**
   - Rehost, Replatform, Repurchase, Refactor, Retire, Retain
   - Chọn theo nhu cầu kinh doanh và độ phức tạp

✅ **DataSync**
   - Truyền dữ liệu tự động (NFS/SMB lên AWS)
   - Nhanh hơn công cụ mã nguồn mở 10 lần
   - Dùng agent cho nguồn on-premises

✅ **DMS (Database Migration Service)**
   - Di chuyển database với downtime tối thiểu
   - Hỗ trợ migration đồng nhất và không đồng nhất
   - Dùng SCT để chuyển schema (khác engine)
   - CDC để sao chép liên tục

✅ **Migration Hub**
   - Dashboard theo dõi tập trung
   - Tích hợp DMS, MGN và công cụ đối tác
   - Gom nhóm ứng dụng và theo dõi tiến độ
   - Dịch vụ miễn phí

✅ **Snow Family**
   - Snowcone: 8 TB, edge computing
   - Snowball: 80-210 TB, migration lớn
   - Snowmobile: 100 PB, chuyển datacenter
   - Dùng khi băng thông hạn chế

✅ **Application Migration Service (MGN)**
   - Migration lift-and-shift (rehost)
   - Sao chép liên tục
   - Cutover tự động
   - Thay thế CloudEndure và SMS

✅ **AWS Backup**
   - Quản lý sao lưu tập trung
   - Sao lưu khác Region, khác tài khoản
   - Chính sách sao lưu và tuân thủ
   - Thiết yếu cho DR và bảo vệ dữ liệu

---

## 7. AWS Backup

### AWS Backup là gì?

**AWS Backup** là dịch vụ sao lưu theo chính sách, được quản lý hoàn toàn, giúp tập trung và tự động hoá việc bảo vệ dữ liệu trên các dịch vụ AWS.

**Lợi ích chính:**
- ✅ **Quản lý tập trung**: một console cho mọi bản sao lưu
- ✅ **Theo chính sách**: tự động đặt lịch và thời gian giữ
- ✅ **Khác Region/khác tài khoản**: copy bản sao lưu để khôi phục thảm hoạ
- ✅ **Tuân thủ**: lifecycle policy và kiểm toán sao lưu
- ✅ **Tiết kiệm**: chỉ trả cho dung lượng sao lưu đã dùng

### Dịch vụ AWS được hỗ trợ

**Compute:**
- Amazon EC2 (instance và EBS volume)
- VMware on AWS

**Storage:**
- Amazon EBS volume
- Amazon EFS file system
- Amazon FSx (Windows File Server, Lustre, OpenZFS, NetApp ONTAP)
- Volume của AWS Storage Gateway

**Database:**
- Amazon RDS (mọi engine)
- Amazon Aurora
- Amazon DynamoDB
- Amazon DocumentDB
- Amazon Neptune

**Khác:**
- Amazon S3
- AWS CloudFormation stack

### Thành phần của AWS Backup

#### 1. Backup Plan

**Backup Plan là gì?**
- Quy định **KHI NÀO** và **BAO LÂU MỘT LẦN** thì sao lưu
- Chỉ định **thời gian giữ** bản sao lưu
- Định nghĩa **lifecycle** (chuyển sang cold storage)
- Copy được bản sao lưu sang Region khác

**Ví dụ Backup Plan:**
```json
{
  "BackupPlanName": "DailyBackupPlan",
  "Rules": [
    {
      "RuleName": "DailyBackup",
      "ScheduleExpression": "cron(0 2 * * ? *)",
      "StartWindowMinutes": 60,
      "CompletionWindowMinutes": 120,
      "Lifecycle": {
        "MoveToColdStorageAfterDays": 30,
        "DeleteAfterDays": 365
      },
      "CopyActions": [
        {
          "DestinationBackupVaultArn": "arn:aws:backup:us-west-2:123456789012:backup-vault:DRVault",
          "Lifecycle": {
            "DeleteAfterDays": 90
          }
        }
      ]
    }
  ]
}
```

**Tần suất sao lưu:**
- Liên tục (point-in-time recovery)
- Hằng giờ
- Mỗi 12 giờ
- Hằng ngày
- Hằng tuần
- Hằng tháng
- Cron expression tự đặt

#### 2. Backup Vault

**Backup Vault là gì?**
- Nơi chứa và tổ chức các bản sao lưu
- Bật được vault lock để **tuân thủ** (WORM - ghi một lần, đọc nhiều lần)
- Gắn resource-based access policy
- Bật mã hoá bằng KMS

**Vault Lock:**
- Bắt buộc theo chính sách thời gian giữ
- Ngăn xoá bản sao lưu (kể cả root user)
- Đáp ứng quy định pháp lý (SEC, HIPAA...)
- Đặt thời gian giữ tối thiểu và tối đa

#### 3. Gán tài nguyên

**Cách gán:**
- **Theo tag**: sao lưu mọi tài nguyên có tag `Backup:Daily`
- **Theo resource ID**: tài nguyên cụ thể (ARN)
- **Theo loại tài nguyên**: mọi RDS instance, mọi EBS volume

**Ví dụ gán theo tag:**
```json
{
  "ResourceType": "*",
  "Tags": {
    "Environment": "Production",
    "Backup": "Required"
  }
}
```

### Tính năng của AWS Backup

#### Sao lưu khác Region

**Mục đích:**
- Khôi phục thảm hoạ
- Yêu cầu tuân thủ
- Dự phòng theo địa lý

**Cách hoạt động:**
1. Bản sao lưu chính ở Region nguồn
2. Tự động copy sang Region đích
3. Do backup plan điều khiển
4. Mỗi Region đặt thời gian giữ riêng

**Ví dụ:**
```
Production (us-east-1)
  └── Backup Vault: PrimaryVault
      └── Sao lưu hằng ngày (giữ 30 ngày)
          ↓ Copy sang Region DR
DR Region (us-west-2)
  └── Backup Vault: DRVault
      └── Bản copy (giữ 90 ngày)
```

#### Sao lưu khác tài khoản

**Trường hợp dùng:**
- Quản lý sao lưu tập trung
- Cách ly về bảo mật
- Yêu cầu tuân thủ

**Kiến trúc:**
```
Tài khoản Production (111111111111)
  └── Tài nguyên (RDS, EC2, EFS)
      └── Sao lưu vào vault tại chỗ
          ↓ Copy sang tài khoản backup
Tài khoản Backup (222222222222)
  └── Backup Vault tập trung
      └── Mọi bản sao lưu của tổ chức
```

**Các bước thiết lập:**
1. Bật AWS Organizations
2. Bật cross-account backup trong phần cài đặt Backup
3. Chia sẻ backup vault bằng AWS RAM
4. Cấu hình backup plan có copy action

#### Backup Policy (AWS Organizations)

**Backup Policy là gì?**
- Chính sách sao lưu cho toàn tổ chức
- Bắt buộc yêu cầu sao lưu trên mọi tài khoản
- Áp ở cấp OU hoặc tài khoản
- Kế thừa xuống theo cây phân cấp

**Ví dụ Backup Policy:**
```json
{
  "plans": {
    "ProdBackupPlan": {
      "regions": ["us-east-1", "us-west-2"],
      "rules": {
        "DailyBackupRule": {
          "schedule_expression": "cron(0 2 * * ? *)",
          "start_backup_window_minutes": 60,
          "complete_backup_window_minutes": 120,
          "lifecycle": {
            "move_to_cold_storage_after_days": 30,
            "delete_after_days": 365
          }
        }
      },
      "selections": {
        "tags": {
          "ProdBackupTag": {
            "iam_role_arn": "arn:aws:iam::$account:role/BackupRole",
            "tag_key": "Backup",
            "tag_value": ["Required", "Daily"]
          }
        }
      }
    }
  }
}
```

### Quản lý lifecycle của bản sao lưu

**Tầng lưu trữ:**
1. **Warm Storage**: truy cập nhanh, giá cao hơn
2. **Cold Storage**: Glacier, rẻ hơn, truy cập chậm hơn

**Chuyển tầng theo lifecycle:**
```
Ngày 0-30: Warm Storage (truy cập thường xuyên)
    ↓
Ngày 30-90: Cold Storage (tuân thủ)
    ↓
Ngày 90+: Xoá (hết thời gian giữ)
```

**Tối ưu chi phí:**
- Chuyển sang cold storage sau 30-90 ngày
- Đặt chính sách xoá hợp lý
- Chỉ dùng continuous backup khi thật cần

### AWS Backup và sao lưu sẵn có của từng dịch vụ

| Tính năng | AWS Backup | Sao lưu sẵn có (ví dụ RDS snapshot) |
|-----------|------------|--------------------------------------|
| Quản lý tập trung | ✅ Có | ❌ Theo từng dịch vụ |
| Tự động theo chính sách | ✅ Có | ⚠️ Hạn chế |
| Copy khác Region | ✅ Tự động | ⚠️ Thủ công |
| Sao lưu khác tài khoản | ✅ Có | ❌ Phức tạp |
| Báo cáo tuân thủ | ✅ Có sẵn | ❌ Thủ công |
| Quản lý lifecycle | ✅ Tự động | ⚠️ Thủ công |
| Nhiều dịch vụ | ✅ Hơn 15 dịch vụ | ❌ Một dịch vụ |
| Chi phí | 💰 Phí lưu bản sao lưu | 💰 Phí lưu snapshot |

**Khi nào dùng AWS Backup:**
- ✅ Phải sao lưu nhiều dịch vụ AWS
- ✅ Cần quản lý tập trung
- ✅ Có yêu cầu khác Region hoặc khác tài khoản
- ✅ Có yêu cầu tuân thủ và kiểm toán
- ✅ Muốn tự động theo chính sách

**Khi nào dùng sao lưu sẵn có:**
- ✅ Sao lưu đơn giản, một dịch vụ
- ✅ Cần gắn chặt với tính năng của dịch vụ
- ✅ Cần tự viết script riêng

### Giám sát AWS Backup

**CloudWatch Metrics:**
- Số backup job thành công/thất bại
- Thời gian chạy của job
- Số recovery point

**Tích hợp EventBridge:**
- Kích hoạt khi backup job xong
- Cảnh báo khi sao lưu lỗi
- Tự động thử restore

**AWS Backup Audit Manager:**
- Báo cáo tuân thủ
- Phát hiện vi phạm chính sách
- Finding tự động

### Giá của AWS Backup

**Thành phần chi phí:**
1. **Lưu trữ bản sao lưu**: giá theo GB-tháng
   - Warm storage: ~$0.05/GB-tháng
   - Cold storage: ~$0.01/GB-tháng
2. **Restore**: giá theo GB được phục hồi
3. **Data Transfer**: phí copy khác Region

**Mẹo tối ưu chi phí:**
- Dùng lifecycle policy để chuyển sang cold storage
- Đặt thời gian giữ hợp lý
- Xoá bản sao lưu không cần
- Dùng incremental backup (tự động)

### Mẹo Thi về AWS Backup

✅ **Điểm chính:**
- AWS Backup sao lưu **tập trung**, **theo chính sách**
- Hỗ trợ **hơn 15 dịch vụ AWS**
- Sao lưu **khác Region** và **khác tài khoản** cho DR
- **Vault Lock** để tuân thủ (WORM)
- Tích hợp **AWS Organizations** để bắt buộc chính sách
- **Quản lý lifecycle** (warm → cold storage → xoá)

✅ **Tình huống hay gặp:**
- "Centralized backup across multiple services" (sao lưu tập trung nhiều dịch vụ) → **AWS Backup**
- "Cross-region disaster recovery backup" (sao lưu DR khác Region) → **AWS Backup với copy action**
- "Enforce backup policies across all accounts" (bắt buộc chính sách trên mọi tài khoản) → **AWS Backup Policy với Organizations**
- "Prevent backup deletion for compliance" (ngăn xoá để tuân thủ) → **Backup Vault Lock**
- "Cost-effective long-term backup retention" (giữ lâu dài, tiết kiệm) → **Lifecycle sang cold storage**

---

## 8. Chiến Lược Khôi Phục Thảm Hoạ (Disaster Recovery)

### RTO và RPO

**Recovery Time Objective (RTO):**
- Cần khôi phục nhanh đến đâu sau thảm hoạ
- Tính từ lúc xảy ra sự cố đến khi phục hồi hoàn toàn
- Ví dụ: RTO = 4 giờ nghĩa là hệ thống phải chạy lại trong 4 giờ

**Recovery Point Objective (RPO):**
- Chấp nhận mất bao nhiêu dữ liệu
- Khoảng thời gian từ bản sao lưu cuối đến lúc sự cố
- Ví dụ: RPO = 1 giờ nghĩa là chỉ được mất tối đa 1 giờ dữ liệu

**RTO và RPO trên trục thời gian:**
```
Sao lưu cuối        Sự cố xảy ra         Hệ thống phục hồi
     |                    |                      |
     |<-- RPO (dữ liệu) ->|<-- RTO (thời gian) ->|
     |                    |                      |
   Backup            Disaster              Recovery
  (8:00 AM)          (9:00 AM)           (11:00 AM)

RPO = 1 giờ (mất dữ liệu từ 8 đến 9 giờ sáng)
RTO = 2 giờ (từ 9 đến 11 giờ sáng để phục hồi)
```

### Bốn chiến lược DR

#### 1. Backup and Restore (rẻ nhất, RTO/RPO cao nhất)

**Kiến trúc:**
- Sao lưu định kỳ vào S3/Glacier
- Khi có sự cố mới restore
- Không có tài nguyên nào chạy ở Region DR

**Đặc điểm:**
- 💰 **Chi phí**: thấp nhất (chỉ phí lưu bản sao lưu)
- ⏱️ **RTO**: vài giờ đến vài ngày
- 💾 **RPO**: vài giờ (tuỳ tần suất sao lưu)

**Trường hợp dùng:** ứng dụng không quan trọng, chấp nhận RTO dài

**Cách triển khai:**
```
Production Region (us-east-1)
  └── Ứng dụng + Database
      └── AWS Backup (hằng ngày)
          ↓
DR Region (us-west-2)
  └── S3 Backup Vault (chỉ có bản sao lưu)
  
Khi có sự cố:
  1. Dựng hạ tầng (CloudFormation)
  2. Restore từ bản sao lưu
  3. Cập nhật DNS
```

#### 2. Pilot Light (chi phí thấp, RTO/RPO trung bình)

**Kiến trúc:**
- Thành phần cốt lõi luôn chạy ở Region DR
- Tài nguyên tối thiểu (vừa đủ để phục hồi nhanh)
- Khi có sự cố thì scale up

**Đặc điểm:**
- 💰 **Chi phí**: thấp (rất ít tài nguyên chạy)
- ⏱️ **RTO**: vài phút đến vài giờ
- 💾 **RPO**: vài phút (sao chép liên tục)

**Trường hợp dùng:** ứng dụng quan trọng, yêu cầu RTO vừa phải

**Cách triển khai:**
```
Production Region (us-east-1)
  ├── Toàn bộ application stack
  └── RDS Primary
      ↓ Sao chép liên tục
DR Region (us-west-2)
  ├── AMI chuẩn bị sẵn
  ├── RDS Read Replica (hoặc Aurora replica)
  └── Rất ít hoặc không có compute instance
  
Khi có sự cố:
  1. Promote RDS read replica thành primary
  2. Scale up compute (Auto Scaling)
  3. Cập nhật DNS trên Route 53
```

#### 3. Warm Standby (chi phí trung bình, RTO/RPO thấp)

**Kiến trúc:**
- Chạy sẵn bản thu nhỏ của toàn bộ môi trường
- Mọi thành phần hoạt động nhưng công suất tối thiểu
- Khi có sự cố thì scale up

**Đặc điểm:**
- 💰 **Chi phí**: trung bình (tài nguyên thu nhỏ đang chạy)
- ⏱️ **RTO**: vài phút
- 💾 **RPO**: vài giây đến vài phút

**Trường hợp dùng:** ứng dụng trọng yếu với kinh doanh

**Cách triển khai:**
```
Production Region (us-east-1)
  ├── Ứng dụng đầy đủ (100% công suất)
  └── RDS Multi-AZ Primary
      ↓ Sao chép đồng bộ
DR Region (us-west-2)
  ├── Application stack nhỏ hơn (30% công suất)
  ├── RDS Read Replica hoặc Aurora Global Database
  └── Auto Scaling sẵn sàng scale up
  
Khi có sự cố:
  1. Promote database
  2. Scale up lên 100% công suất
  3. Route 53 health check tự động failover
```

#### 4. Multi-Site Active/Active (đắt nhất, RTO/RPO thấp nhất)

**Kiến trúc:**
- Môi trường production đầy đủ ở nhiều Region
- Cả hai nơi cùng phục vụ người dùng
- Failover tức thì

**Đặc điểm:**
- 💰 **Chi phí**: cao nhất (nhân đôi toàn bộ)
- ⏱️ **RTO**: tức thời (tự động)
- 💾 **RPO**: gần bằng 0 (đồng bộ liên tục)

**Trường hợp dùng:** ứng dụng sống còn, không được downtime

**Cách triển khai:**
```
Production Region 1 (us-east-1)
  ├── Toàn bộ application stack (50% traffic)
  ├── Aurora Global Database (Primary)
  └── DynamoDB Global Tables
      ↕ Sao chép hai chiều
Production Region 2 (us-west-2)
  ├── Toàn bộ application stack (50% traffic)
  ├── Aurora Global Database (Secondary)
  └── DynamoDB Global Tables
  
Route 53: geoproximity routing hoặc weighted routing
Sự cố: tự động failover, không cần can thiệp
```

### So sánh các chiến lược DR

| Chiến lược | RTO | RPO | Chi phí | Trường hợp dùng |
|------------|-----|-----|---------|-----------------|
| **Backup & Restore** | Giờ-Ngày | Giờ | 💰 Thấp nhất | Không quan trọng, nhạy chi phí |
| **Pilot Light** | 10 phút-Giờ | Phút | 💰💰 Thấp | Ứng dụng quan trọng, chấp nhận downtime |
| **Warm Standby** | Phút | Giây | 💰💰💰 Trung bình | Ứng dụng trọng yếu |
| **Multi-Site** | Tức thời | Gần 0 | 💰💰💰💰 Cao nhất | Sống còn, không downtime |

### Best Practice cho DR

✅ **Xác định yêu cầu:**
- Ghi rõ RTO và RPO chấp nhận được
- Hiểu tác động kinh doanh của downtime
- Cân bằng chi phí và tính sẵn sàng

✅ **Tự động hoá mọi thứ:**
- Dùng CloudFormation cho hạ tầng
- Tự động failover bằng Route 53 health check
- Kiểm thử phần tự động hoá thường xuyên

✅ **Diễn tập thường xuyên:**
- Lên lịch diễn tập DR
- Viết quy trình
- Cập nhật runbook

✅ **Giám sát và cảnh báo:**
- CloudWatch alarm cho độ trễ sao chép
- Route 53 health check
- AWS Health Dashboard

✅ **Sao chép dữ liệu:**
- **RDS**: Read Replica, Multi-AZ, Aurora Global Database
- **DynamoDB**: Global Tables
- **S3**: Cross-Region Replication (CRR)
- **EBS**: copy snapshot sang Region DR
- **EFS**: sao lưu vào S3, sao chép bằng DataSync

### Mẹo Thi về Disaster Recovery

✅ **Ghép từ khoá trong đề:**
- "Lowest cost DR" (DR rẻ nhất) → **Backup and Restore**
- "Core components always running" (thành phần cốt lõi luôn chạy) → **Pilot Light**
- "Scaled-down version running" (chạy bản thu nhỏ) → **Warm Standby**
- "Zero downtime, both sites active" (không downtime, hai nơi cùng chạy) → **Multi-Site Active/Active**
- "RTO in minutes, RPO in seconds" (RTO vài phút, RPO vài giây) → **Warm Standby hoặc Multi-Site**
- "Acceptable data loss of 1 hour" (được mất 1 giờ dữ liệu) → **RPO = 1 giờ** → Backup & Restore hoặc Pilot Light
- "Recover within 10 minutes" (phục hồi trong 10 phút) → **RTO = 10 phút** → Warm Standby hoặc Multi-Site

---

## 9. Tóm Tắt Cho Kỳ Thi



**Tình huống 1: di chuyển database lớn**
- Giải pháp: DMS có Multi-AZ, Full Load + CDC
- Nếu khác engine: chạy SCT trước

**Tình huống 2: đồng bộ file liên tục**
- Giải pháp: DataSync với task theo lịch
- Phương án khác: Storage Gateway để truy cập hybrid

**Tình huống 3: chuyển 500 server**
- Giải pháp: Application Migration Service (MGN)
- Theo dõi bằng Migration Hub

**Tình huống 4: băng thông hạn chế, 50 TB dữ liệu**
- Giải pháp: AWS Snowball Edge
- Sau đó dùng DataSync cho phần thay đổi tăng thêm

**Tình huống 5: theo dõi nhiều công cụ migration**
- Giải pháp: AWS Migration Hub
- Một dashboard cho mọi công cụ

---

## 8. Bài Thực Hành

### Lab 1: di chuyển database bằng DMS
1. Tạo database nguồn và đích (RDS)
2. Tạo DMS replication instance
3. Cấu hình source và target endpoint
4. Tạo migration task (Full Load + CDC)
5. Theo dõi tiến độ
6. Xác minh dữ liệu

### Lab 2: truyền file bằng DataSync
1. Dựng NFS share làm nguồn (hoặc dùng S3)
2. Triển khai DataSync agent (nếu là on-premises)
3. Tạo DataSync task
4. Cấu hình đích (S3, EFS)
5. Chạy task và theo dõi

### Lab 3: thiết lập Migration Hub
1. Chọn home region
2. Kết nối công cụ migration
3. Phát hiện server (Application Discovery Service)
4. Tạo application group
5. Theo dõi tiến độ migration

---

## 9. Tài Liệu Bổ Sung

### Tài liệu AWS
- [AWS Migration Hub](https://docs.aws.amazon.com/migrationhub/)
- [AWS Database Migration Service](https://docs.aws.amazon.com/dms/)
- [AWS DataSync](https://docs.aws.amazon.com/datasync/)
- [AWS Application Migration Service](https://docs.aws.amazon.com/mgn/)

### Whitepaper của AWS
- AWS Cloud Adoption Framework
- AWS Migration Best Practices
- Database Migration Guide

### Đào tạo của AWS
- AWS Migration Learning Plan
- Deep Dive on AWS Migration Services
- Hands-on DMS Workshop

---

## Tra Cứu Nhanh

| Dịch vụ | Mục đích | Tính năng chính |
|---------|----------|-----------------|
| **DataSync** | Truyền dữ liệu tự động | Nhanh gấp 10, dùng agent |
| **DMS** | Di chuyển database | Downtime tối thiểu, CDC |
| **Migration Hub** | Theo dõi migration | Dashboard tập trung |
| **SCT** | Chuyển đổi schema | Migration database khác engine |
| **MGN** | Di chuyển server | Lift-and-shift, sao chép liên tục |
| **Snow Family** | Truyền dữ liệu bằng thiết bị vật lý | Khi băng thông hạn chế |
| **Transfer Family** | Truyền file được quản lý | SFTP/FTPS vào S3/EFS |

---

**Module tiếp theo:** [11-Analytics →](../11-Analytics/README.md)

**Module trước:** [← 09-Monitoring](../09-Monitoring/README.md)
