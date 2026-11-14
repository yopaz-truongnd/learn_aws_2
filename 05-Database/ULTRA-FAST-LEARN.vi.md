# 05: Database Services - Tóm Tắt Siêu Tốc (Ultra Fast Learning) 🚀

## Amazon RDS (Relational Database Service)

### Các Database Engine được hỗ trợ
- PostgreSQL, MySQL, MariaDB, Oracle, Microsoft SQL Server, và **Amazon Aurora**.

### Các tính năng then chốt trong đề thi
- **Sao lưu tự động (Automated Backups)**: Lưu giữ từ 1 đến 35 ngày (mặc định 7 ngày), hỗ trợ khôi phục về bất kỳ thời điểm nào trong quá khứ (PITR - Point-in-time Recovery đến từng giây).
- **Sao lưu thủ công (Manual Snapshots)**: Do người dùng chủ động kích hoạt, được lưu giữ vĩnh viễn cho đến khi bạn chủ động xóa.
- **Multi-AZ Deployment**: Sao chép đồng bộ (Synchronous), **chuyên dùng cho Khắc phục sự cố & Tính sẵn sàng cao (High Availability / Disaster Recovery)**, máy Standby không thể dùng để đọc dữ liệu.
- **Read Replicas (Bản sao chỉ đọc)**: Sao chép bất đồng bộ (Asynchronous), **chuyên dùng để tăng tốc đọc (Read scaling)**, hỗ trợ tối đa **15 bản sao**, có thể đặt xuyên Region (Cross-Region).

### So sánh Multi-AZ vs Read Replicas (Cực kỳ hay thi!)
| Tiêu chí | RDS Multi-AZ | Read Replicas |
|---|---|---|
| **Mục đích chính** | Sẵn sàng cao & Tự động phục hồi (HA/DR) | Tăng tải đọc (Read Scaling) & Báo cáo |
| **Cơ chế sao chép** | **Đồng bộ (Synchronous)** - Không mất dữ liệu | **Bất đồng bộ (Asynchronous)** |
| **Chuyển đổi dự phòng (Failover)** | **Tự động 100%** (Cập nhật bản ghi DNS) | Thủ công (Phải promote replica thành standalone DB) |
| **Phạm vi địa lý** | Trong cùng một Region (Khác AZ) | Có thể cùng Region hoặc **Cross-Region** |
| **Điểm kết nối (Endpoint)** | 1 DNS Endpoint duy nhất (Tự trỏ sang Standby khi lỗi) | Mỗi Replica có một Endpoint DNS riêng biệt |
| **Có đọc dữ liệu được không?** | ❌ **KHÔNG** (Standby chỉ ngủ chờ sự cố) | ✅ **CÓ** (Ứng dụng kết nối vào để truy vấn SELECT) |

---

## Amazon Aurora (Hệ CSDL điện toán đám mây cao cấp)

### Các đặc tính vượt trội của Aurora
- **Tương thích hoàn toàn** với mã nguồn mở MySQL (nhanh gấp 5 lần) và PostgreSQL (nhanh gấp 3 lần).
- **Cơ chế lưu trữ độc quyền**: Tự động nhân bản **6 bản sao trải rộng trên 3 Availability Zones** (Quorum: 4/6 ghi thành công, 3/6 đọc thành công).
- Tự động co giãn dung lượng từ 10 GB đến 128 TB (tự tăng theo từng khối 10 GB).
- Tự phục hồi dữ liệu ổ cứng (Self-healing).
- Thời gian tự động chuyển đổi dự phòng khi máy chủ chính lỗi: **dưới 30 giây**.
- Hỗ trợ tối đa **15 Aurora Replicas** (với độ trễ sao chép cực thấp < 10ms).

### Các loại Endpoint của Aurora
- **Writer Endpoint**: Luôn trỏ tới Master instance hiện tại (xử lý cả đọc và ghi).
- **Reader Endpoint**: Tự động cân bằng tải kết nối đọc tới toàn bộ các Read Replicas.
- **Custom Endpoint**: Gom nhóm một số instance theo nhu cầu riêng (ví dụ: nhóm chuyên chạy báo cáo nặng).

### Aurora Serverless & Global Database
- **Aurora Serverless (v2)**: Tự động tăng giảm dung lượng tính toán (ACU) theo thời gian thực tính theo giây. Rất phù hợp cho workload biến động thất thường, không thường xuyên.
- **Aurora Global Database**: 1 Region chính (Đọc/Ghi) sao chép sang tối đa **10 Secondary Regions** (Chỉ đọc) với độ trễ sao chép xuyên lục địa dưới 1 giây, RTO < 1 phút.

---

## Amazon DynamoDB (NoSQL Cơ sở dữ liệu phi quan hệ)

### Đặc điểm cốt lõi của DynamoDB
- Cơ sở dữ liệu NoSQL dạng **Key-Value và Document**, Serverless 100%.
- Cung cấp độ trễ ổn định **dưới 10 mili-giây (Single-digit millisecond latency)** ở bất kỳ quy mô nào.
- Kích thước tối đa của một bản ghi (Item): **400 KB**.
- **Khóa chính (Primary Key)**:
  - *Partition Key (Khóa phân vùng)*: Khóa băm duy nhất.
  - *Composite Key (Partition Key + Sort Key)*: Cho phép truy vấn theo dải giá trị linh hoạt.

### Hai chế độ công suất (Capacity Modes)
- **Provisioned Mode (Cấp phát trước)**: Bạn tự đặt chỉ số RCU (Read Capacity Units) và WCU (Write Capacity Units). Chi phí rẻ hơn, phù hợp khi lưu lượng ổn định, dự đoán được.
- **On-Demand Mode (Theo yêu cầu)**: Tự động co giãn theo từng request, trả tiền đúng số lượt đọc/ghi thực tế. Phù hợp khi lưu lượng biến động đột biến khó lường.
- **Quy đổi**:
  - `1 WCU` = Ghi 1 bản ghi dung lượng tới 1 KB mỗi giây.
  - `1 RCU` = Đọc 1 bản ghi dung lượng tới 4 KB (Strongly Consistent) hoặc 8 KB (Eventually Consistent) mỗi giây.

### Các tính năng nâng cao của DynamoDB
- **DynamoDB Accelerator (DAX)**: Bộ nhớ đệm In-memory chuyên dụng đặt trước DynamoDB, giảm độ trễ từ mili-giây xuống **micro-giây**.
- **Global Tables**: Bảng dữ liệu đa vùng (Multi-Region, Multi-Active), tự động đồng bộ 2 chiều giữa các Region với độ trễ dưới 1 giây.
- **DynamoDB Streams**: Ghi lại dòng thời gian thay đổi của từng item (thêm, sửa, xóa) trong vòng 24 giờ (rất hay kết hợp với AWS Lambda).
- **TTL (Time to Live)**: Tự động xóa các bản ghi hết hạn mà không tốn chi phí WCU.

---

## Amazon ElastiCache (Bộ nhớ đệm In-Memory Caching)

### So sánh Redis vs Memcached
| Tính năng | Redis (Khuyên dùng trong 90% câu hỏi thi) | Memcached |
|---|:---:|:---:|
| **Lưu trữ bền bỉ (Persistence)** | ✅ Có (AOF, RDB Snapshots) | ❌ Không (Mất sạch khi restart) |
| **Sao lưu và khôi phục (Backup & Restore)** | ✅ Có | ❌ Không |
| **Tính sẵn sàng cao Multi-AZ** | ✅ Có (Tự động failover) | ❌ Không |
| **Bản sao chỉ đọc (Read Replicas)** | ✅ Có | ❌ Không |
| **Hỗ trợ Pub/Sub, Geospatial** | ✅ Có | ❌ Không |
| **Xử lý đa luồng (Multi-threading)** | ❌ Đơn luồng | ✅ Đa luồng (Scale-up CPU tốt) |

---

## Các hệ CSDL chuyên biệt khác của AWS
- **Amazon Redshift**: Kho dữ liệu phân tích kinh doanh (Data Warehouse, OLAP), lưu trữ theo dạng cột (Columnar storage), xử lý truy vấn song song ồ ạt (MPP) ở quy mô Petabyte. **Không dùng cho giao dịch OLTP**.
- **Amazon DocumentDB**: Tương thích hoàn toàn với MongoDB (JSON Document).
- **Amazon Neptune**: Cơ sở dữ liệu đồ thị (Graph Database), tối ưu cho mạng xã hội, phát hiện gian lận tài chính, biểu đồ tri thức (Knowledge graph).
- **Amazon QLDB**: Cơ sở dữ liệu sổ cái (Ledger), bất biến (immutable), xác minh bằng thuật toán băm mật mã học (cryptographically verifiable).
- **Amazon Timestream**: Cơ sở dữ liệu chuỗi thời gian (Time-series), tối ưu cho thiết bị IoT và số liệu viễn thám.
