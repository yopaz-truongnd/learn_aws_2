# Dịch vụ Database - Câu hỏi luyện tập (Practice Questions)

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi luyện tập nguyên bản** được biên soạn cho mục đích học tập dựa trên tài liệu chính thức của AWS. Đây **KHÔNG PHẢI là đề thi thật** trích xuất từ kỳ thi chứng chỉ AWS.

## Câu hỏi Chuẩn Đề thi (SAA-C03)

---

### Câu hỏi 1
Một công ty cần một cơ sở dữ liệu quan hệ (relational database) có khả năng tự động mở rộng (automatic scaling), độ sẵn sàng cao trên nhiều AZ (multi-AZ high availability) và tự động chuyển vùng khi có sự cố (automatic failover). Họ muốn giảm thiểu tối đa công việc quản trị database. Dịch vụ nào nên được sử dụng?

A. Amazon RDS MySQL  
B. Amazon Aurora  
C. Amazon DynamoDB  
D. Amazon Redshift  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon Aurora** cung cấp:
  - Tương thích hoàn toàn với MySQL/PostgreSQL
  - Hiệu năng gấp 5 lần MySQL, 3 lần PostgreSQL
  - Tự động mở rộng dung lượng lưu trữ (lên đến 128 TB)
  - Kiến trúc Multi-AZ mặc định (lưu 6 bản sao trên 3 AZ)
  - Tự động failover (< 30 giây)
  - Có tùy chọn Serverless
- DynamoDB là NoSQL (không phải relational), Redshift là Data Warehouse (OLAP), RDS yêu cầu nhiều tác vụ quản trị hơn Aurora.

**So sánh Aurora vs RDS**:
- **Aurora**: Hiệu năng vượt trội, auto-scaling storage, replication cực nhanh
- **RDS**: MySQL/PostgreSQL tiêu chuẩn, đơn giản hơn

**Các tính năng nổi bật của Aurora**:
- Hỗ trợ lên đến 15 read replicas
- Sao lưu liên tục lên S3
- Phục hồi về bất kỳ thời điểm nào (Point-in-time recovery)
- Backtrack (tua ngược trạng thái database mà không cần restore snapshot)

**Tài liệu tham khảo:** Amazon Aurora, RDS vs Aurora
</details>

---

### Câu hỏi 2
Một ứng dụng yêu cầu độ trễ dưới 1 mili-giây (sub-millisecond latency) cho các thao tác đọc/ghi, cùng khả năng tự động mở rộng để xử lý hàng triệu request mỗi giây. Nên sử dụng cơ sở dữ liệu nào?

A. Amazon RDS  
B. Amazon DynamoDB  
C. Amazon Aurora  
D. Amazon DocumentDB  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon DynamoDB** là cơ sở dữ liệu NoSQL được quản lý hoàn toàn (fully managed):
  - Độ trễ phản hồi tính bằng mili-giây đơn chữ số (single-digit millisecond latency), và có thể đạt microsecond với DAX
  - Khả năng mở rộng quy mô xử lý hơn 10 nghìn tỷ request/ngày
  - Tự động mở rộng (Automatic scaling)
  - Tích hợp sẵn sao chép phân tán qua Multi-AZ
  - Hỗ trợ chế độ Serverless (on-demand pricing)

**Các tính năng nổi bật của DynamoDB**:
- Mô hình dữ liệu Key-value và Document
- DynamoDB Streams (bắt giữ các thay đổi dữ liệu theo thời gian thực - CDC)
- Global Tables (sao chép đa vùng multi-region active-active)
- DynamoDB Accelerator (DAX) cho độ trễ microsecond
- Point-in-time recovery (PITR)
- Hai chế độ tính dung lượng: On-demand và Provisioned capacity

**Khi nào nên chọn DynamoDB**:
- Cần mở rộng quy mô cực lớn (extreme scale)
- Khối lượng tải biến động khó lường
- Cần độ trễ cực thấp (< 10ms)
- Mô hình dữ liệu dạng key-value hoặc document

**Tài liệu tham khảo:** Amazon DynamoDB, NoSQL Databases
</details>

---

### Câu hỏi 3
Một công ty muốn cache kết quả truy vấn cơ sở dữ liệu để giảm tải đọc trên RDS database và cải thiện thời gian phản hồi của ứng dụng. Nên sử dụng dịch vụ nào?

A. Amazon CloudFront  
B. Amazon ElastiCache  
C. DynamoDB Accelerator (DAX)  
D. Amazon S3  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon ElastiCache** cung cấp bộ nhớ đệm in-memory phân tán cho các ứng dụng web và cơ sở dữ liệu quan hệ (RDS):
  - Hỗ trợ engine Redis hoặc Memcached
  - Độ trễ microsecond
  - Giảm tải đọc đáng kể cho database phía sau
  - Lưu trữ session, bảng xếp hạng (leaderboards), phân tích thời gian thực
- DAX chỉ dùng riêng cho DynamoDB, không dùng cho RDS.

**So sánh các engine ElastiCache**:

| Tính năng | Redis | Memcached |
|-----------|-------|-----------|
| **Cấu trúc dữ liệu** | Đa dạng phức tạp (strings, hashes, lists, sets, sorted sets) | Đơn giản (strings / key-value) |
| **Tính bền vững (Persistence)** | Có (RDB snapshots, AOF) | Không (mất khi restart) |
| **Sao chép (Replication)** | Có (Multi-AZ với failover tự động) | Không |
| **Pub/Sub** | Có | Không |
| **Sorted Sets** | Có (rất mạnh cho leaderboards) | Không |
| **Đa luồng (Multi-threaded)** | Không (single-threaded core) | Có |

**Mô hình phổ biến**: Application → ElastiCache → RDS (Cache-aside pattern)

**Tài liệu tham khảo:** Amazon ElastiCache, Caching Strategies
</details>

---

### Câu hỏi 4
Một kho dữ liệu (data warehouse) cần chạy các truy vấn phân tích phức tạp trên quy mô petabyte dữ liệu. Dịch vụ cơ sở dữ liệu AWS nào là THÍCH HỢP NHẤT?

A. Amazon RDS  
B. Amazon DynamoDB  
C. Amazon Redshift  
D. Amazon Aurora  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Amazon Redshift** là dịch vụ data warehouse cấp đám mây:
  - Lưu trữ theo cột (Columnar storage) giúp nén dữ liệu tối ưu và đọc các cột cần thiết nhanh chóng
  - Kiến trúc xử lý song song quy mô lớn (Massively Parallel Processing - MPP)
  - Khả năng mở rộng quy mô hàng Petabyte
  - Truy vấn bằng chuẩn SQL (tương thích PostgreSQL)
  - Tích hợp sâu với S3, EMR, AWS Glue

**Các tính năng của Redshift**:
- Lưu trữ theo cột (columnar) tối ưu hóa truy vấn OLAP
- Redshift Spectrum: Truy vấn trực tiếp dữ liệu dạng mở (Parquet, CSV, ORC) trên S3 mà không cần nạp vào Redshift
- Tự động backup và chụp snapshot
- Mã hóa dữ liệu tại chỗ (at rest) và trên đường truyền (in transit)
- Concurrency Scaling: Tự động bổ sung cụm xử lý khi lượng truy vấn đột biến
- Result caching: Lưu kết quả truy vấn lặp lại

**So sánh Redshift vs RDS**:
- **Redshift**: Dùng cho phân tích (OLAP), Data Warehouse, Business Intelligence, báo cáo lịch sử
- **RDS**: Dùng cho giao dịch trực tuyến (OLTP), hoạt động nghiệp vụ hàng ngày (transactional)

**Tài liệu tham khảo:** Amazon Redshift, Data Warehousing
</details>

---

### Câu hỏi 5
Một ứng dụng MongoDB cần được di chuyển (migrate) lên AWS với ít sự thay đổi về mã nguồn nhất. Nên sử dụng dịch vụ nào?

A. Amazon RDS  
B. Amazon DynamoDB  
C. Amazon DocumentDB  
D. Amazon Neptune  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Amazon DocumentDB** (with MongoDB compatibility) là cơ sở dữ liệu tài liệu được quản lý hoàn toàn:
  - Tương thích với các driver và công cụ của MongoDB (phiên bản 3.6, 4.0, 5.0)
  - Tách biệt lớp tính toán (compute) và lớp lưu trữ (storage)
  - Tự động mở rộng lưu trữ lên đến 64 TB
  - Hỗ trợ tới 15 read replicas
  - Kiến trúc Multi-AZ, backup tự động liên tục lên S3

**Công cụ chuyển đổi:** Sử dụng AWS Database Migration Service (DMS) để chuyển dữ liệu từ MongoDB sang DocumentDB dễ dàng.

**Khi nào nên dùng**:
- Các hệ thống hiện tại đang viết trên nền MongoDB
- Mô hình dữ liệu JSON document
- Cần dịch vụ được quản lý toàn diện trên AWS

**Tài liệu tham khảo:** Amazon DocumentDB, MongoDB on AWS
</details>

---

### Câu hỏi 6
Một ứng dụng cần lưu trữ và truy vấn các mối quan hệ phức tạp giữa các thực thể dữ liệu (kết nối mạng xã hội, hệ thống phát hiện gian lận). Cơ sở dữ liệu nào là PHÙ HỢP NHẤT?

A. Amazon RDS  
B. Amazon DynamoDB  
C. Amazon Neptune  
D. Amazon DocumentDB  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Amazon Neptune** là dịch vụ graph database (cơ sở dữ liệu đồ thị) nhanh, đáng tin cậy và được quản lý hoàn toàn:
  - Tối ưu hóa để lưu trữ và điều hướng các tập dữ liệu có tính liên kết cao (nodes, edges, properties)
  - Hỗ trợ các mô hình và ngôn ngữ đồ thị phổ biến: Apache TinkerPop Gremlin, W3C SPARQL, openCypher
  - Khả năng Multi-AZ, read replicas, mã hóa KMS

**Các ca sử dụng tiêu biểu của Neptune**:
- Mạng xã hội (bạn bè của bạn bè, mối quan hệ tương tác)
- Phát hiện gian lận tài chính (fraud detection - truy vết dòng tiền qua nhiều mắt xích)
- Hệ thống gợi ý (recommendation engines)
- Đồ thị tri thức (knowledge graphs)
- Bản đồ cấu trúc mạng (network topology), chuỗi cung ứng (supply chain)

**So sánh Graph vs Relational**:
- **Graph**: Xử lý các phép duyệt quan hệ nhiều cấp cực kỳ nhanh và trực quan
- **Relational**: Các câu lệnh JOIN đa tầng (nhiều bảng) sẽ làm suy giảm hiệu năng nghiêm trọng khi quan hệ trở nên phức tạp

**Tài liệu tham khảo:** Amazon Neptune, Graph Databases
</details>

---

### Câu hỏi 7
Một công ty cần chạy cơ sở dữ liệu RDS với cơ chế tự động chuyển đổi dự phòng (automatic failover) sang một instance dự phòng (standby instance) tại một AZ khác khi gặp sự cố. Cần cấu hình tính năng nào?

A. RDS Read Replicas  
B. RDS Multi-AZ Deployment  
C. RDS Snapshots  
D. RDS Cross-Region Replication  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **RDS Multi-AZ Deployment** cung cấp độ sẵn sàng cao (High Availability) và khả năng chịu lỗi (fault tolerance):
  - Đồng bộ hóa dữ liệu thời gian thực (synchronous replication) sang một standby instance ở AZ khác
  - Tự động failover trong vòng 1-2 phút khi có sự cố mà không cần đổi Connection String/Endpoint
  - Standby instance không thể nhận truy vấn đọc/ghi thông thường (chỉ phục vụ dự phòng)

**So sánh Multi-AZ vs Read Replicas**:

| Tính năng | Multi-AZ | Read Replicas |
|-----------|----------|---------------|
| **Mục đích chính** | Độ sẵn sàng cao (High Availability / DR) | Mở rộng năng lực đọc (Read Scaling) |
| **Cơ chế sao chép** | Đồng bộ (Synchronous) | Bất đồng bộ (Asynchronous) |
| **Xử lý sự cố** | Failover tự động hoàn toàn | Phải promote replica lên primary thủ công |
| **Khả năng truy cập** | Standby không thể truy cập đọc | Replica phục vụ truy vấn đọc bình thường |
| **Phạm vi vùng** | Cùng một Region (khác AZ) | Cùng Region hoặc khác Region (Cross-Region) |

**Nguyên nhân kích hoạt Multi-AZ Failover**:
- Sự cố hạ tầng tại Availability Zone chính
- Instance chính bị lỗi phần cứng
- Ổ đĩa lưu trữ bị lỗi
- Quá trình bảo trì, nâng cấp phần mềm theo lịch (planned maintenance)

**Tài liệu tham khảo:** RDS Multi-AZ, High Availability
</details>

---

### Câu hỏi 8
Một ứng dụng sử dụng DynamoDB nhưng cần hỗ trợ các truy vấn linh hoạt trên các thuộc tính không phải là primary key. Cần sử dụng tính năng nào?

A. DynamoDB Streams  
B. DynamoDB Global Secondary Index (GSI)  
C. DynamoDB Auto Scaling  
D. DynamoDB Accelerator (DAX)  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Global Secondary Index (GSI)**:
  - Cho phép định nghĩa một partition key và sort key hoàn toàn khác so với bảng gốc
  - Giúp truy vấn dữ liệu theo các thuộc tính phi khóa chính
  - Có thể tạo hoặc xóa tại bất kỳ thời điểm nào sau khi bảng đã được tạo
  - Truy vấn qua GSI sử dụng cơ chế đọc eventually consistent

**So sánh các loại Index trong DynamoDB**:

| Loại Index | Cặp khóa (Keys) | Chiếu thuộc tính (Projection) | Thời điểm tạo |
|------------|-----------------|-------------------------------|---------------|
| **LSI (Local Secondary Index)** | Cùng Partition Key, khác Sort Key | Tùy chọn thuộc tính chiếu theo | Chỉ tạo được lúc tạo bảng |
| **GSI (Global Secondary Index)** | Khác Partition Key và khác Sort Key | Tùy chọn thuộc tính chiếu theo | Bất kỳ lúc nào |

**Ví dụ thực tế**:
- Bảng chính: Partition Key = `UserID`
- GSI: Partition Key = `Email`
- Ứng dụng giờ đây có thể tìm kiếm người dùng qua Email mà không cần quét toàn bộ bảng (Scan).

**Tài liệu tham khảo:** DynamoDB Indexes, GSI vs LSI
</details>

---

### Câu hỏi 9
Một công ty muốn đạt được độ trễ mức microsecond cho các thao tác đọc trên bảng DynamoDB. Cần kích hoạt tính năng nào?

A. DynamoDB Streams  
B. DynamoDB Global Tables  
C. DynamoDB Accelerator (DAX)  
D. DynamoDB Auto Scaling  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **DynamoDB Accelerator (DAX)**:
  - Cụm bộ nhớ đệm in-memory được quản lý hoàn toàn dành riêng cho DynamoDB
  - Đưa độ trễ từ mức mili-giây xuống mức microsecond
  - Tương thích hoàn toàn với API của DynamoDB, không cần sửa đổi logic code ứng dụng (drop-in replacement qua SDK)

**Lợi ích của DAX**:
- Tăng tốc độ đọc gấp 10 lần cho các tác vụ đọc nhiều (read-heavy)
- Giảm tải trực tiếp Read Capacity Units (RCU) trên bảng DynamoDB
- Quản lý bộ đệm theo cơ chế write-through

**So sánh DAX vs ElastiCache**:
- **DAX**: Tối ưu riêng và tích hợp liền mạch với DynamoDB
- **ElastiCache**: Đa năng cho nhiều loại nguồn dữ liệu, yêu cầu viết code quản lý logic cache trong ứng dụng

**Tài liệu tham khảo:** DynamoDB Accelerator (DAX), Caching
</details>

---

### Câu hỏi 10
Một cơ sở dữ liệu RDS cần đáp ứng lượng truy cập đọc tăng cao đột biến trong khi lượng ghi rất thấp. Giải pháp nào là HIỆU QUẢ VỀ CHI PHÍ NHẤT?

A. Nâng cấp lên instance có cấu hình lớn hơn (Scale up)  
B. Kích hoạt tính năng RDS Multi-AZ  
C. Tạo các RDS Read Replicas  
D. Dùng ElastiCache  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **RDS Read Replicas**:
  - Sao chép bất đồng bộ từ primary DB instance
  - Chuyển hướng các câu truy vấn đọc (SELECT) sang các Read Replica để giảm tải cho primary instance
  - Chi phí rẻ hơn nhiều so với việc nâng cấp instance chính lên loại rất lớn
  - Multi-AZ chỉ dùng cho High Availability, standby instance không thể phục vụ tải đọc thông thường

**Các trường hợp áp dụng Read Replica**:
- Ứng dụng có tỷ lệ đọc áp đảo (read-heavy)
- Chạy các báo cáo phân tích, thống kê mà không ảnh hưởng tới người dùng đang giao dịch
- Tăng tốc truy cập cho người dùng ở xa (Cross-Region Read Replica)

**Tài liệu tham khảo:** RDS Read Replicas, Read Scaling
</details>

---

### Câu hỏi 11
Một ứng dụng toàn cầu yêu cầu bảng DynamoDB phải được sao chép xuyên suốt nhiều AWS Region với độ trễ đọc và ghi nội vùng cực thấp. Cần sử dụng tính năng nào?

A. DynamoDB Streams  
B. DynamoDB Global Tables  
C. DynamoDB Cross-Region Replication  
D. AWS Database Migration Service  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **DynamoDB Global Tables**:
  - Giải pháp cơ sở dữ liệu đa vùng (multi-region), đa chủ thể (multi-active / active-active)
  - Sao chép dữ liệu hai chiều tự động giữa các Region được chỉ định
  - Ứng dụng có thể đọc và ghi cục bộ tại Region gần nhất với độ trễ sub-second
  - Cơ chế giải quyết xung đột: Last-writer-wins (dựa trên timestamp)

**Điều kiện cần có để dùng Global Tables**:
- Phải kích hoạt DynamoDB Streams (chế độ NEW_AND_OLD_IMAGES)
- Tên bảng và cấu trúc khóa chính phải giống nhau ở tất cả các Region

**Tài liệu tham khảo:** DynamoDB Global Tables, Multi-Region
</details>

---

### Câu hỏi 12
Một công ty cần đảm bảo các bản sao lưu của cơ sở dữ liệu RDS được lưu trữ trong 90 ngày để tuân thủ quy định pháp lý. Cần cấu hình như thế nào?

A. Thiết lập Automated Backups với thời gian lưu trữ 90 ngày  
B. Tạo các Manual Snapshot  
C. Kết hợp cả Automated Backups (35 ngày) và Manual Snapshots  
D. Thiết lập RDS Cross-Region Replication  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **RDS Automated Backups**: Thời gian lưu trữ tối đa chỉ cho phép từ **1 đến 35 ngày**.
- **Manual Snapshots (Bản chụp thủ công)**: Được lưu giữ vô thời hạn cho đến khi người dùng chủ động xóa.
- Do đó, đối với yêu cầu lưu trữ 90 ngày: Cần kích hoạt automated backups cho nhu cầu phục hồi hàng ngày (tối đa 35 ngày) kết hợp với việc lập lịch tạo manual snapshots và lưu trữ dài hạn (hoặc chuyển sang AWS Backup / S3 Glacier).

**So sánh các loại backup trong RDS**:

| Loại Backup | Thời gian lưu trữ | Tự xóa khi xóa DB? | Ca sử dụng |
|-------------|-------------------|--------------------|------------|
| **Automated** | 1 đến 35 ngày | Có (mặc định xóa theo DB) | Phục hồi dữ liệu về từng mốc thời gian (PITR) |
| **Manual** | Vô thời hạn (cho đến khi xóa thủ công) | Không (vẫn tồn tại sau khi DB bị xóa) | Tuân thủ lưu trữ dài hạn, mốc kiểm toán |

**Tài liệu tham khảo:** RDS Backups, Backup Retention
</details>

---

### Câu hỏi 13
Một ứng dụng cần lưu trữ dữ liệu dạng chuỗi thời gian (time-series data) phát sinh từ các cảm biến IoT với chính sách tự động xóa/chuyển vùng dữ liệu cũ. Cơ sở dữ liệu nào là PHÙ HỢP NHẤT?

A. Amazon DynamoDB  
B. Amazon RDS  
C. Amazon Timestream  
D. Amazon Redshift  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Amazon Timestream** là dịch vụ cơ sở dữ liệu chuỗi thời gian (time-series database) được thiết kế chuyên biệt:
  - Tối ưu hóa cho dữ liệu IoT, hệ thống giám sát DevOps, và phân tích viễn thông
  - Tích hợp sẵn cơ chế quản lý vòng đời dữ liệu (tự động luân chuyển dữ liệu từ bộ nhớ in-memory sang bộ nhớ magnetic lưu trữ giá rẻ)
  - Tích hợp sẵn các hàm phân tích chuỗi thời gian chuyên sâu
  - Tốc độ xử lý nhanh hơn tới 1000 lần và chi phí chỉ bằng 1/10 so với việc lưu trữ trên RDBMS truyền thống

**Tài liệu tham khảo:** Amazon Timestream, Time-Series Databases
</details>

---

### Câu hỏi 14
Một công ty muốn di chuyển một cơ sở dữ liệu Oracle on-premises lên AWS với thời gian gián đoạn dịch vụ (downtime) là tối thiểu. Nên sử dụng dịch vụ nào?

A. AWS Database Migration Service (DMS)  
B. AWS DataSync  
C. AWS Snowball  
D. Xuất file thủ công và nhập lại (Manual export/import)  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Database Migration Service (AWS DMS)**:
  - Cho phép di chuyển database lên AWS nhanh chóng và an toàn với thời gian gián đoạn gần như bằng 0
  - Database nguồn vẫn hoạt động và phục vụ ứng dụng bình thường trong suốt quá trình đồng bộ
  - Hỗ trợ cả di chuyển đồng nhất (homogeneous: Oracle sang Oracle) và không đồng nhất (heterogeneous: Oracle sang PostgreSQL/Aurora thông qua công cụ AWS Schema Conversion Tool - SCT)
  - Hỗ trợ cơ chế Change Data Capture (CDC) để bắt và sao chép các giao dịch mới nhất liên tục cho đến lúc chuyển đổi chính thức (cutover)

**Tài liệu tham khảo:** AWS Database Migration Service, Database Migration
</details>

---

### Câu hỏi 15
Một ứng dụng sử dụng RDS MySQL đang hoạt động. Do yêu cầu bảo mật mới, công ty muốn mã hóa cơ sở dữ liệu hiện tại đang chưa được mã hóa. Đâu là phương án triển khai chính xác?

A. Bật tính năng mã hóa trực tiếp trên database instance hiện tại  
B. Tạo snapshot của database hiện tại, sao chép snapshot đó với tùy chọn mã hóa được bật, sau đó restore snapshot đã mã hóa thành một database instance mới  
C. Sử dụng AWS KMS để mã hóa dữ liệu tại chỗ (in-place)  
D. Xuất toàn bộ dữ liệu ra file rồi import lại vào instance có bật mã hóa  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Không thể bật mã hóa trực tiếp trên một RDS instance đã được tạo trước đó ở trạng thái không mã hóa**.
- **Quy trình chuẩn hóa để mã hóa RDS**:
  1. Tạo snapshot của DB instance chưa mã hóa.
  2. Dùng tính năng Copy Snapshot và chọn khóa AWS KMS để mã hóa bản copy này.
  3. Restore snapshot đã mã hóa thành một DB instance mới.
  4. Cập nhật Connection String / CNAME DNS của ứng dụng sang instance mới.
  5. Xóa bỏ instance cũ sau khi hoàn tất kiểm tra.

**Tài liệu tham khảo:** RDS Encryption, Encrypting Existing Databases
</details>

---

### Câu hỏi 16
Bảng DynamoDB của một ứng dụng có lưu lượng truy cập biến đổi rất thất thường trong ngày, có những khoảng thời gian đột biến cao và những lúc hầu như không có truy cập. Nên chọn chế độ phân bổ dung lượng nào để tối ưu hóa chi phí?

A. Chế độ Provisioned Capacity  
B. Chế độ On-Demand Capacity  
C. Chế độ Reserved Capacity  
D. Chế độ Auto Scaling  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **On-Demand Capacity Mode**:
  - Tính phí theo từng request đọc/ghi thực tế phát sinh (pay-per-request)
  - Không cần lập kế hoạch dự toán tài nguyên (no capacity planning)
  - Tự động đáp ứng ngay lập tức các đợt tải đột biến mà không bị điều tiết (throttling)
  - Rất tối ưu chi phí cho các ứng dụng có lưu lượng không thể dự đoán hoặc có thời gian nhàn rỗi kéo dài

**So sánh các chế độ dung lượng**:

| Chế độ | Phù hợp nhất cho | Cách tính phí | Khả năng mở rộng |
|--------|------------------|---------------|-------------------|
| **On-Demand** | Lưu lượng thất thường, khó đoán trước | Theo số lượng request | Tự động hoàn toàn |
| **Provisioned** | Lưu lượng ổn định, dễ dự báo | Theo giờ (dựa trên RCU/WCU đã cấu hình) | Thủ công hoặc qua Auto Scaling |

**Tài liệu tham khảo:** DynamoDB Capacity Modes, On-Demand vs Provisioned
</details>

---

### Câu hỏi 17
Một ứng dụng yêu cầu thực hiện các giao dịch tuân thủ chuẩn ACID (Atomicity, Consistency, Isolation, Durability) trên nhiều bảng DynamoDB khác nhau. Cần sử dụng tính năng nào?

A. DynamoDB Streams  
B. DynamoDB Transactions  
C. DynamoDB Batch Operations  
D. DynamoDB Global Tables  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **DynamoDB Transactions**:
  - Cung cấp tính năng xử lý giao dịch ACID nguyên tử (all-or-nothing operations)
  - Hỗ trợ thao tác phối hợp trên tối đa 100 items hoặc 4 MB dữ liệu trong một hoặc nhiều bảng cùng một AWS account và region
  - Cung cấp hai API chính: `TransactWriteItems` (ghi đồng thời) và `TransactGetItems` (đọc nhất quán tại thời điểm)
- `BatchWriteItem` hay `BatchGetItem` không đảm bảo tính nguyên tử ACID (một phần có thể thành công trong khi phần khác thất bại).

**Tài liệu tham khảo:** DynamoDB Transactions, ACID Compliance
</details>

---

### Câu hỏi 18
Một công ty muốn theo dõi các thay đổi dữ liệu theo thời gian thực trên bảng DynamoDB để cập nhật các materialized view và kích hoạt các luồng công việc xử lý tiếp theo. Cần kích hoạt tính năng nào?

A. DynamoDB Auto Scaling  
B. DynamoDB Streams  
C. DynamoDB Backups  
D. CloudWatch Events  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **DynamoDB Streams**:
  - Ghi nhận trình tự các thay đổi ở cấp độ item (Insert, Update, Delete) theo đúng thứ tự thời gian
  - Cung cấp dữ liệu thay đổi gần như theo thời gian thực (độ trễ < 1 giây)
  - Dữ liệu trong Stream được lưu trữ trong vòng 24 giờ
  - Thường được kết nối trực tiếp với AWS Lambda để xử lý logic sự kiện (Event-driven Architecture)

**Các tùy chọn dữ liệu trong Stream (Stream View Types)**:
- **KEYS_ONLY**: Chỉ chứa các thuộc tính khóa của item
- **NEW_IMAGE**: Toàn bộ item sau khi thay đổi
- **OLD_IMAGE**: Toàn bộ item trước khi thay đổi
- **NEW_AND_OLD_IMAGES**: Cả hình ảnh trước và sau khi thay đổi

**Tài liệu tham khảo:** DynamoDB Streams, Change Data Capture
</details>

---

### Câu hỏi 19
Một cụm cơ sở dữ liệu Aurora cần phục vụ các truy vấn phân tích, báo cáo nặng mà không làm ảnh hưởng đến hiệu năng của các giao dịch ghi sản xuất (production traffic). Cần cấu hình giải pháp nào?

A. Aurora Read Replicas với Reader hoặc Custom Endpoint  
B. Aurora Serverless  
C. Aurora Global Database  
D. RDS Read Replicas  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **Aurora Read Replicas**:
  - Cung cấp khả năng mở rộng đọc lên đến 15 replicas
  - Độ trễ sao chép cực thấp (< 10ms) nhờ chung lớp lưu trữ phân tán (shared distributed storage)
  - Có thể định cấu hình **Custom Endpoint** để nhóm các replica có cấu hình lớn dành riêng cho các truy vấn phân tích/báo cáo, tách biệt hoàn toàn khỏi traffic của người dùng thông thường

**Tài liệu tham khảo:** Aurora Read Replicas, Aurora Endpoints
</details>

---

### Câu hỏi 20
Một ứng dụng Serverless cần một cơ sở dữ liệu có thể tự động mở rộng và thu hẹp tài nguyên tính toán dựa trên khối lượng công việc thực tế mà không cần quản lý máy chủ. Lựa chọn nào là PHÙ HỢP NHẤT?

A. RDS với Auto Scaling  
B. Aurora Serverless  
C. DynamoDB On-Demand  
D. Cả B và C đều phù hợp  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: D**

**Giải thích:**
Cả hai tùy chọn đều là cơ sở dữ liệu phi máy chủ (Serverless) lý tưởng trên AWS:
- **Aurora Serverless**: Dành cho nhu cầu cơ sở dữ liệu quan hệ (SQL/RDBMS), tự động bật/tắt và mở rộng dung lượng tính toán (ACUs) theo nhu cầu.
- **DynamoDB On-Demand**: Dành cho nhu cầu cơ sở dữ liệu NoSQL, tự động xử lý mở rộng thông lượng theo từng request mà không cần quan tâm đến server hay provisioning.

**Tài liệu tham khảo:** Aurora Serverless, DynamoDB On-Demand
</details>

---

### Câu hỏi 21
Một đội ngũ phát triển cần một cơ sở dữ liệu được quản lý hoàn toàn, có khả năng mở rộng cao, độ sẵn sàng cao và tương thích với Apache Cassandra cho ứng dụng hiện có của họ. Họ nên sử dụng dịch vụ AWS nào?

A. Amazon Keyspaces  
B. Amazon DynamoDB  
C. Amazon RDS for PostgreSQL  
D. Amazon Aurora  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **Amazon Keyspaces (for Apache Cassandra)** là dịch vụ cơ sở dữ liệu tương thích hoàn toàn với Apache Cassandra, được quản lý toàn diện (managed) và serverless.
- Hỗ trợ ngôn ngữ truy vấn Cassandra Query Language (CQL) và tương thích với các driver Cassandra hiện hành.
- DynamoDB là NoSQL nhưng dùng API riêng biệt của AWS, không tương thích giao thức CQL của Cassandra.
- RDS và Aurora là các hệ quản trị cơ sở dữ liệu quan hệ (RDBMS).

**Tài liệu tham khảo:** Amazon Keyspaces, Managed Cassandra
</details>

---

### Câu hỏi 22
Một tổ chức tài chính cần một cơ sở dữ liệu dạng sổ cái (ledger database) được quản lý hoàn toàn, có tính bất biến (immutable) và có thể kiểm chứng bằng mật mã học (cryptographically verifiable) để ghi lại toàn bộ lịch sử các giao dịch tài chính. Họ nên sử dụng dịch vụ AWS nào?

A. Amazon QLDB  
B. Amazon Aurora  
C. Amazon RDS  
D. Amazon DynamoDB  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **Amazon QLDB (Quantum Ledger Database)** là cơ sở dữ liệu sổ cái được quản lý hoàn toàn, cung cấp một nhật ký giao dịch minh bạch, bất biến và có thể kiểm chứng độc lập bằng mật mã học (sử dụng chuỗi hàm băm mã hóa SHA-256 tương tự blockchain nhưng có hiệu năng và tốc độ cao hơn).
- Dữ liệu đã ghi vào sổ cái QLDB thì không thể sửa đổi hoặc xóa (append-only log).
- Aurora, RDS và DynamoDB cho phép cập nhật, ghi đè và xóa dữ liệu thông thường nên không đảm bảo tính bất biến nguyên bản của sổ cái.

**Tài liệu tham khảo:** Amazon QLDB, Ledger Database
</details>

---

## Tổng kết Chương Database

**Tổng số câu hỏi**: 22  
**Các chủ đề đã bao phủ**:
- Amazon RDS (Multi-AZ, Read Replicas, Backups, Encryption)
- Amazon Aurora (Features, Read Replicas, Serverless, Endpoints)
- Amazon DynamoDB (Capacity Modes, Indexes, Streams, Transactions, DAX, Global Tables)
- Amazon ElastiCache (Redis vs Memcached)
- Amazon Redshift (Data Warehousing, OLAP)
- Amazon DocumentDB (MongoDB-compatible)
- Amazon Neptune (Graph Database)
- Amazon Timestream (Time-Series)
- AWS Database Migration Service (DMS) & SCT
- Amazon Keyspaces (Cassandra-compatible)
- Amazon QLDB (Ledger Database)

**Mẹo thi chứng chỉ (Exam Tips)**:
- **Chọn loại Database phù hợp yêu cầu**:
  - Quan hệ giao dịch (OLTP): **RDS, Aurora**
  - NoSQL Khóa - Giá trị (Key-Value): **DynamoDB**
  - NoSQL Tài liệu (Document): **DocumentDB**
  - Đồ thị liên kết phức tạp (Graph): **Neptune**
  - Kho dữ liệu phân tích quy mô lớn (OLAP): **Redshift**
  - Chuỗi thời gian (Time-Series / IoT): **Timestream**
  - Bộ đệm in-memory tốc độ cao: **ElastiCache** (Redis/Memcached) hoặc **DAX** (dành riêng cho DynamoDB)
  - Sổ cái bất biến, kiểm chứng mã hóa: **QLDB**
  - Tương thích Cassandra: **Keyspaces**
- **Độ sẵn sàng cao vs Mở rộng đọc**:
  - **RDS Multi-AZ**: Đồng bộ (Synchronous), tự động failover, mục đích là High Availability/DR, standby instance không nhận truy vấn đọc.
  - **Read Replicas**: Bất đồng bộ (Asynchronous), mục đích là mở rộng năng lực đọc (Read Scaling), có thể đặt cùng hoặc khác Region.
- **DynamoDB**:
  - GSI: Khác partition key, tạo bất kỳ lúc nào.
  - LSI: Cùng partition key, chỉ tạo được khi tạo bảng.
  - Streams: Ghi nhận thay đổi, kích hoạt Lambda.
  - DAX: Đưa độ trễ đọc từ mili-giây xuống microsecond.
  - Global Tables: Multi-Region Active-Active.
