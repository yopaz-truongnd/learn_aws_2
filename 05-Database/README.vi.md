# Module 05: Dịch Vụ Cơ Sở Dữ Liệu (Database)

## Tổng Quan
AWS có đầy đủ các dịch vụ database cho nhiều nhu cầu khác nhau. Module này trình bày database quan hệ, NoSQL, cache và data warehouse.

## Mục Tiêu Học Tập
- Hiểu các tính năng của RDS và Aurora
- Nắm vững DynamoDB cho workload NoSQL
- Triển khai cache bằng ElastiCache và DAX
- Làm việc với Redshift cho phân tích dữ liệu
- Chọn đúng database cho từng trường hợp

---

## 1. Amazon RDS (Relational Database Service)

### RDS là gì?
- Dịch vụ **database quan hệ do AWS quản lý**
- Tự động cấp phát, vá lỗi, sao lưu, phục hồi
- Multi-AZ cho khôi phục thảm hoạ
- Read Replica để mở rộng
- Hỗ trợ: **PostgreSQL, MySQL, MariaDB, Oracle, SQL Server, Aurora**

### Tính năng của RDS

**Automated Backup (sao lưu tự động)**
- Sao lưu đầy đủ hằng ngày trong maintenance window
- Transaction log được sao lưu mỗi 5 phút
- Thời gian giữ: **1 đến 35 ngày** (mặc định 7)
- Point-in-Time Recovery (PITR - phục hồi về một thời điểm)
- Backup bị xoá khi bạn xoá RDS instance (có thể chọn giữ lại)

**Manual Snapshot**
- Do người dùng chủ động tạo
- Thời gian giữ: **bao lâu tuỳ bạn**
- Copy được sang Region khác

**Storage Auto Scaling**
- Tự động tăng dung lượng
- Đặt ngưỡng tối đa (Maximum Storage Threshold)
- Hữu ích cho workload khó đoán

### RDS Multi-AZ (khôi phục thảm hoạ)
- **Sao chép đồng bộ (synchronous)** sang bản standby ở AZ khác
- **Một tên DNS** - tự động failover
- Tăng **tính sẵn sàng** (không tăng hiệu năng)
- Failover khi:
  - AZ bị sự cố
  - DB chính bị lỗi
  - Đổi loại instance
  - Vá hệ điều hành
- **Tự động failover** (60-120 giây)
- Không dùng để scale (muốn scale thì dùng Read Replica)

### RDS Read Replica (mở rộng khả năng đọc)
- **Sao chép bất đồng bộ (asynchronous)** (eventually consistent - nhất quán sau cùng)
- Tối đa **15 Read Replica**
  - Trong cùng AZ
  - Khác AZ
  - Khác Region
- **Nâng cấp (promote) thành database độc lập** được
- Mỗi replica có **DNS endpoint riêng**
- Trường hợp dùng: báo cáo, phân tích, workload đọc nhiều

**Chi phí mạng**:
- **Miễn phí** với replica cùng Region
- **Tính phí** khi sao chép khác Region

### Bảo mật RDS
- **Mã hoá khi lưu trữ (at rest)**: KMS (phải bật lúc khởi tạo)
  - Master được mã hoá → replica cũng được mã hoá
  - Không mã hoá trực tiếp được DB đang chưa mã hoá (snapshot → mã hoá → restore)
- **Mã hoá khi truyền (in transit)**: SSL/TLS
- **IAM Authentication**: cho MySQL và PostgreSQL
- **Security Group**: kiểm soát truy cập mạng
- **Không có SSH** (trừ RDS Custom)

### RDS Proxy
- Database proxy do AWS quản lý hoàn toàn
- **Connection pooling** - giảm tải cho database
- **Serverless, tự mở rộng**
- Giúp database hoạt động hiệu quả hơn nhờ bớt áp lực
- **Giảm 66% thời gian failover**
- Bắt buộc được **IAM authentication**
- Chỉ truy cập được từ trong VPC (không công khai)

### RDS Custom
- Cho **Oracle và SQL Server**
- Truy cập được hệ điều hành và database bên dưới
- Tự cấu hình, cài bản vá
- Tắt chế độ tự động hoá để tuỳ biến
- Nếu cần toàn quyền kiểm soát thì dùng **EC2** sẽ tốt hơn

---

## 2. Amazon Aurora

### Aurora là gì?
- Database **độc quyền của AWS** (tối ưu cho cloud)
- Tương thích với **PostgreSQL và MySQL**
- **Nhanh gấp 5 lần MySQL**, **gấp 3 lần PostgreSQL**
- Dung lượng tự mở rộng: **10 GB đến 128 TB**
- Tối đa **15 Read Replica** (sao chép nhanh hơn RDS)
- **Tự động failover** dưới 30 giây
- Đắt hơn RDS 20%

### Tính sẵn sàng cao của Aurora
- **6 bản sao dữ liệu trên 3 AZ**:
  - Ghi cần 4/6 bản
  - Đọc cần 3/6 bản
- Tự phục hồi (self-healing) nhờ sao chép peer-to-peer
- Dữ liệu trải (striped) trên hàng trăm volume
- **Một master** nhận ghi (failover trong 30 giây)
- **Cross-Region Replication** (độ trễ < 1 giây)

### Aurora DB Cluster
- **Writer Endpoint**: trỏ tới master (tự đổi khi failover)
- **Reader Endpoint**: cân bằng tải giữa các Read Replica
- **Custom Endpoint**: trỏ tới một nhóm instance được chọn

### Tính năng của Aurora

**Aurora Replica - Auto Scaling**
- Tự động thêm/bớt replica theo chỉ số
- Reader Endpoint tự cập nhật theo

**Aurora Custom Endpoint**
- Định nghĩa một nhóm instance
- Ví dụ: chạy truy vấn phân tích trên một số instance riêng

**Aurora Serverless**
- **Tự động khởi tạo database** và auto scaling
- Trả tiền theo giây
- Phù hợp workload **ít dùng, ngắt quãng, khó đoán**
- Không phải tính trước dung lượng
- Ví dụ: môi trường dev/test

**Aurora Multi-Master**
- **Luôn ghi được liên tục**
- Mọi node đều đọc và ghi
- Failover tức thì (sẵn sàng cao cho thao tác ghi)

**Aurora Global Database**
- **1 primary Region** (đọc/ghi)
- Tối đa **10 secondary Region** (chỉ đọc) *(tăng từ 5 vào năm 2025)*
- Tổng cộng tối đa **16 Read Replica trên các secondary Region**
- Độ trễ sao chép **< 1 giây**
- **< 1 phút** để promote secondary Region (khôi phục thảm hoạ)

**Aurora Machine Learning**
- Tích hợp với **SageMaker** và **Comprehend**
- Dự đoán bằng giao diện SQL
- Trường hợp dùng: phát hiện gian lận, phân tích cảm xúc, gợi ý sản phẩm

**Aurora Backtrack**
- **Quay về bất kỳ thời điểm nào** mà không cần backup
- Có trên Aurora tương thích MySQL

---

## 3. Amazon DynamoDB

### DynamoDB là gì?
- Database **NoSQL** do AWS quản lý hoàn toàn
- **Serverless**, tự mở rộng
- **Hàng triệu request/giây**
- **Độ trễ thấp** (vài mili giây)
- **Sẵn sàng cao** (3 AZ)
- **Tích hợp với IAM**

### Cơ bản về DynamoDB

**Table**
- Tập hợp các item
- Bắt buộc có **Primary Key** (chọn lúc tạo bảng)
- Số item (dòng) không giới hạn

**Item**
- Tương tự dòng
- Kích thước tối đa **400 KB**

**Attribute**
- Tương tự cột
- Lồng nhau được (tối đa 32 cấp)
- Có thể thêm dần theo thời gian

**Primary Key**

*Partition Key (HASH)*:
- Phải duy nhất
- Giá trị phải đa dạng (phân bố đều)
- Ví dụ: user_id

*Partition Key + Sort Key (HASH + RANGE)*:
- Tổ hợp phải duy nhất
- Dữ liệu được gom theo partition key
- Ví dụ: user_id + timestamp

### Chế độ dung lượng đọc/ghi của DynamoDB

**Provisioned Mode (mặc định)**
- Khai báo RCU (Read Capacity Unit) và WCU (Write Capacity Unit)
- Phải lên kế hoạch dung lượng trước
- Trả tiền theo dung lượng đã đặt
- Có thể bật auto scaling
- **1 RCU** = 1 lần đọc strongly consistent/giây (hoặc 2 lần eventually consistent) cho item tới 4 KB
- **1 WCU** = 1 lần ghi/giây cho item tới 1 KB

**On-Demand Mode**
- Tự động mở rộng
- Không cần tính dung lượng
- Trả tiền theo request (đắt hơn)
- Phù hợp **workload khó đoán**
- **Đắt hơn 2,5 lần** so với provisioned

### Tính năng nâng cao của DynamoDB

**DynamoDB Accelerator (DAX)**
- **Cache trong bộ nhớ** cho DynamoDB
- **Độ trễ micro giây**
- Không phải sửa code ứng dụng
- TTL 5 phút (mặc định)
- Multi-AZ (tối thiểu 3 node)
- Giải quyết vấn đề Hot Key

**DynamoDB Streams**
- **Luồng có thứ tự ghi lại các thay đổi** của bảng
- Giữ: **24 giờ**
- Trường hợp dùng:
  - Phản ứng theo thay đổi trong thời gian thực
  - Phân tích
  - Ghi sang bảng dẫn xuất
  - Sao chép khác Region
- Bên đọc:
  - Lambda (Event Source Mapping)
  - Kinesis Data Streams (cách mới hơn)

**Global Tables**
- Sao chép **nhiều Region, multi-active**
- Sao chép active-active
- Độ trễ thấp cho người dùng toàn cầu
- **Bắt buộc bật DynamoDB Streams**
- Đọc và ghi ở bất kỳ Region nào

**DynamoDB Time To Live (TTL)**
- Tự động xoá item khi qua mốc hết hạn
- Không tốn thêm phí
- Trường hợp dùng: tuân thủ quy định, giảm dung lượng

**Sao lưu DynamoDB**

*On-Demand Backup*:
- Bản sao đầy đủ để giữ lâu dài
- Không ảnh hưởng hiệu năng
- Restore ra bảng mới

*Point-In-Time Recovery (PITR)*:
- Sao lưu liên tục trong 35 ngày gần nhất
- Phục hồi về bất kỳ thời điểm nào
- Phải bật trước

**Index của DynamoDB**

*Local Secondary Index (LSI)*:
- **Sort Key thay thế**
- Dùng chung Partition Key
- Phải tạo cùng lúc tạo bảng
- Tối đa **5 LSI** mỗi bảng

*Global Secondary Index (GSI)*:
- **Partition Key thay thế + Sort Key tuỳ chọn**
- Tạo được sau khi đã có bảng
- Tối đa **20 GSI** mỗi bảng
- Có RCU/WCU riêng

### DynamoDB Transaction
- Giao dịch **ACID**
- Nhiều thao tác cùng thành công hoặc cùng thất bại
- **Chế độ đọc**: Eventual, Strong, Transactional
- **Chế độ ghi**: Standard, Transactional
- Tốn gấp 2 lần RCU/WCU

### Bảo mật DynamoDB
- VPC Endpoint
- IAM policy để kiểm soát truy cập
- Mã hoá khi lưu trữ (KMS) và khi truyền (SSL/TLS)
- Point-in-time recovery
- Global Tables
- DynamoDB Streams tích hợp với Lambda

---

## 4. Amazon ElastiCache

### ElastiCache là gì?
- **Database trong bộ nhớ (in-memory)** do AWS quản lý
- **Redis** hoặc **Memcached**
- Hiệu năng cao, độ trễ thấp
- Giảm tải cho database với workload đọc nhiều
- Giúp ứng dụng trở nên **stateless**

### Redis và Memcached

| Tính năng | Redis | Memcached |
|-----------|-------|-----------|
| **Kiểu dữ liệu** | Nâng cao (Set, Sorted Set, List) | Đơn giản (String) |
| **Replication** | Multi-AZ có failover | Nhiều node (sharding) |
| **Lưu bền** | Snapshot, AOF | Không lưu bền |
| **Backup/Restore** | Có | Không |
| **Transaction** | Có | Không |
| **Pub/Sub** | Có | Không |
| **Lua Script** | Có | Không |
| **Geospatial** | Có | Không |
| **Đa luồng** | Không | Có |

### Chiến lược cache với ElastiCache

**Lazy Loading / Cache-Aside**
1. Ứng dụng kiểm tra cache
2. Nếu không có (miss), đọc từ database
3. Ghi vào cache
- Ưu: chỉ cache dữ liệu thực sự được hỏi
- Nhược: chậm khi cache miss, dữ liệu có thể cũ

**Write Through**
1. Ứng dụng ghi vào database
2. Đồng thời ghi vào cache
- Ưu: dữ liệu không bao giờ cũ
- Nhược: ghi tốn thêm, cache cả dữ liệu không cần

**Time To Live (TTL)**
- Đặt thời hạn cho dữ liệu trong cache
- Cân bằng giữa dữ liệu cũ và cache miss

### Tính năng riêng của Redis

**Redis Sorted Set**
- Bảng xếp hạng, ranking
- Cập nhật theo thời gian thực

**Redis Replication**
- **Tắt Cluster Mode**:
  - Một primary, tối đa 5 replica
  - Sao chép bất đồng bộ
  - Multi-AZ để tự động failover
- **Bật Cluster Mode**:
  - Dữ liệu chia theo shard
  - Tối đa 500 node mỗi cluster
  - Mở rộng khả năng ghi tốt hơn

---

## 5. Amazon Redshift

### Redshift là gì?
- **Data warehouse** (OLAP - xử lý phân tích trực tuyến)
- **Lưu theo cột (columnar)**
- Thực thi truy vấn song song quy mô lớn (MPP)
- **Nhanh hơn Athena** với truy vấn phức tạp
- Trả tiền theo node đã cấp
- Tích hợp công cụ BI (Tableau, PowerBI, QuickSight)

### Kiến trúc Redshift
- **Leader Node**: lập kế hoạch truy vấn, tổng hợp kết quả
- **Compute Node**: chạy truy vấn, gửi kết quả về leader
- **Loại node**:
  - Dense Compute (dc2): hiệu năng cao
  - Dense Storage (ds2): tập dữ liệu lớn
  - RA3: lưu trữ được quản lý, tách rời compute và storage

### Redshift Spectrum
- Truy vấn dữ liệu trong **S3 mà không cần nạp vào**
- Xử lý song song quy mô lớn
- Dùng cluster Redshift sẵn có
- Hỗ trợ dữ liệu có cấu trúc và phi cấu trúc

### Tính năng của Redshift

**Snapshot**
- Sao lưu theo thời điểm
- Tự động: mỗi 8 giờ hoặc 5 GB
- Giữ: 1-35 ngày
- Snapshot thủ công: giữ đến khi bạn xoá
- Copy được sang Region khác

**Redshift Enhanced VPC Routing**
- Ép mọi lưu lượng đi qua VPC
- Bảo mật và giám sát tốt hơn

**Concurrency Scaling**
- Tự thêm năng lực khi truy vấn tăng đột biến
- Trả tiền theo giây cho cluster bổ sung

**Workload Management (WLM)**
- Ưu tiên truy vấn
- Quản lý hàng đợi

---

## 6. Amazon DocumentDB

### DocumentDB là gì?
- Database tài liệu **tương thích MongoDB**
- AWS quản lý hoàn toàn
- Dung lượng tự mở rộng tới 64 TB
- **Sao chép trên 3 AZ**
- Hàng triệu request/giây
- Giống như "Aurora dành cho MongoDB"

---

## 7. Amazon Neptune

### Neptune là gì?
- **Graph database** (database đồ thị) do AWS quản lý
- Lưu hàng tỷ quan hệ
- Truy vấn đồ thị với độ trễ mili giây
- **Multi-AZ**, có Read Replica
- Trường hợp dùng:
  - Mạng xã hội
  - Knowledge graph
  - Phát hiện gian lận
  - Hệ thống gợi ý

---

## 8. Amazon Keyspaces

### Keyspaces là gì?
- Database tương thích **Apache Cassandra**
- Serverless
- Tự mở rộng
- Bảng được sao chép 3 lần trên nhiều AZ
- CQL (Cassandra Query Language)

---

## 9. Amazon QLDB (Quantum Ledger Database)

### QLDB là gì?
- **Ledger database** (database sổ cái)
- Hệ thống ghi chép **bất biến (immutable)**
- Kiểm chứng được bằng mật mã
- Theo dõi mọi thay đổi theo thời gian
- **Có cơ quan trung tâm** (không phi tập trung như blockchain)
- Trường hợp dùng: giao dịch tài chính, chuỗi cung ứng, hồ sơ pháp lý

---

## 10. Amazon Timestream

### Timestream là gì?
- **Database chuỗi thời gian (time series)**
- Serverless, tự mở rộng
- Lưu và phân tích hàng nghìn tỷ sự kiện/ngày
- Nhanh hơn 1000 lần, rẻ bằng 1/10 so với database quan hệ
- Có sẵn hàm phân tích
- Trường hợp dùng: IoT, ứng dụng vận hành, phân tích thời gian thực

---

## So Sánh Các Database

| Database | Loại | Trường hợp dùng |
|----------|------|-----------------|
| **RDS** | Quan hệ (SQL) | OLTP, ứng dụng truyền thống |
| **Aurora** | Quan hệ (SQL) | Cloud-native, hiệu năng cao |
| **DynamoDB** | NoSQL (Key-Value) | Serverless, độ trễ thấp, mobile/web |
| **ElastiCache** | In-Memory | Cache, lưu session |
| **Redshift** | Data Warehouse | OLAP, phân tích, BI |
| **DocumentDB** | NoSQL (Document) | Workload MongoDB |
| **Neptune** | Graph | Mạng xã hội, phát hiện gian lận |
| **Keyspaces** | NoSQL (Wide Column) | Workload Cassandra |
| **QLDB** | Ledger | Lịch sử bất biến, kiểm chứng được |
| **Timestream** | Time Series | IoT, metric, sự kiện |

---

## Câu Hỏi Luyện Tập

1. **Dịch vụ database nào tự động failover dưới 30 giây?**
   - A. RDS MySQL
   - B. Aurora
   - C. DynamoDB
   - D. Redshift
   
   **Đáp án**: B

2. **Thời gian giữ tối đa của RDS automated backup là bao lâu?**
   - A. 7 ngày
   - B. 30 ngày
   - C. 35 ngày
   - D. 90 ngày
   
   **Đáp án**: C

3. **Tính năng nào của DynamoDB cho độ trễ micro giây?**
   - A. DynamoDB Streams
   - B. Global Tables
   - C. DAX
   - D. PITR
   
   **Đáp án**: C

4. **Dịch vụ AWS nào phù hợp nhất để cache mà vẫn lưu bền và sao lưu được?**
   - A. ElastiCache for Memcached
   - B. ElastiCache for Redis
   - C. DynamoDB
   - D. RDS
   
   **Đáp án**: B

---

## Bài Thực Hành

### Lab 1: RDS Multi-AZ
1. Tạo RDS MySQL instance bật Multi-AZ
2. Kết nối và tạo database mẫu
3. Bật automated backup
4. Tạo manual snapshot
5. Restore từ snapshot

### Lab 2: Aurora Read Replica
1. Tạo Aurora cluster
2. Thêm Read Replica
3. Kết nối tới writer endpoint và reader endpoint
4. Kiểm tra cân bằng tải

### Lab 3: DynamoDB
1. Tạo bảng DynamoDB
2. Thêm item bằng console
3. Tạo GSI
4. Truy vấn bằng partition key và GSI
5. Bật DynamoDB Streams

### Lab 4: ElastiCache
1. Tạo ElastiCache Redis cluster
2. Cấu hình security group
3. Kết nối từ EC2 instance
4. Thử thao tác set/get
5. Giám sát bằng CloudWatch

---

## Điểm Cần Nhớ

✅ RDS Multi-AZ dành cho khôi phục thảm hoạ (đồng bộ), Read Replica dành cho mở rộng (bất đồng bộ)  
✅ Aurora nhanh gấp 5 lần MySQL, dung lượng tự mở rộng, tối đa 15 Read Replica  
✅ DynamoDB là NoSQL serverless, dùng DAX để đạt độ trễ micro giây  
✅ ElastiCache Redis hỗ trợ lưu bền và replication, Memcached đơn giản hơn  
✅ Redshift dành cho data warehouse (OLAP), không dành cho OLTP  
✅ Dùng RDS Proxy để giảm chi phí kết nối tới database  
✅ DynamoDB Global Tables cho sao chép active-active nhiều Region  
✅ Aurora Global Database có độ trễ sao chép < 1 giây  
✅ Chọn database theo: quan hệ hay NoSQL, OLTP hay OLAP, yêu cầu độ trễ  
✅ RDS automated backup bị xoá khi xoá instance (trừ khi chọn giữ lại)  

---

## Tài Liệu Bổ Sung

- [Amazon RDS Documentation](https://docs.aws.amazon.com/rds/)
- [Amazon Aurora Documentation](https://docs.aws.amazon.com/aurora/)
- [Amazon DynamoDB Documentation](https://docs.aws.amazon.com/dynamodb/)
- [Amazon ElastiCache Documentation](https://docs.aws.amazon.com/elasticache/)
- [Database Comparison Guide](https://aws.amazon.com/products/databases/)

---

**Module trước**: [Module 04: Storage Services](../04-Storage/README.md)  
**Module tiếp theo**: [Module 06: Networking & Content Delivery](../06-Networking/README.md)
