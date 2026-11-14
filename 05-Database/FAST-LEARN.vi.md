# ⚡ Học Nhanh - Dịch Vụ Cơ Sở Dữ Liệu (Database Services)

> **Thời gian hoàn thành**: 60–75 phút | **Tỷ trọng đề thi**: ~15–20% (Chủ đề xuất hiện liên tục trong mọi bài toán kiến trúc)

---

## 🎯 Bảng chọn dịch vụ cơ sở dữ liệu (5 phút)

```
DỮ LIỆU QUAN HỆ BẢNG BIỂU (SQL, ACID, JOIN)? ──────► Amazon RDS hoặc Amazon Aurora
DỮ LIỆU PHI QUAN HỆ KEY-VALUE / DOCUMENT (NoSQL)? ──► Amazon DynamoDB
BỘ NHỚ ĐỆM TĂNG TỐC TRUY VẤN (In-Memory Cache)? ────► Amazon ElastiCache (Redis)
KHO DỮ LIỆU PHÂN TÍCH BÁO CÁO DOANH NGHIỆP (OLAP)? ─► Amazon Redshift
ĐỒ THỊ MẠNG XÃ HỘI, PHÁT HIỆN GIAN LẬN (Graph)? ────► Amazon Neptune
CSDL SỔ CÁI BẤT BIẾN GIAO DỊCH TÀI CHÍNH (Ledger)? ──► Amazon QLDB
DỮ LIỆU THIẾT BỊ IOT THEO DÒNG THỜI GIAN? ──────────► Amazon Timestream
CSDL TƯƠNG THÍCH MONGODB? ──────────────────────────► Amazon DocumentDB
```

---

## 📊 Bảng so sánh 3 hệ CSDL quan trọng nhất

| Tiêu chí | Amazon RDS | Amazon Aurora | Amazon DynamoDB |
|---|---|---|---|
| **Mô hình** | Relational SQL (Postgres, MySQL...) | Cloud-native Relational SQL | NoSQL (Key-Value & Document) |
| **Tính sẵn sàng Multi-AZ** | Tùy chọn bật/tắt (Standby instance) | **Mặc định lưu 6 bản sao trên 3 AZ** | **Mặc định Multi-AZ (Serverless)** |
| **Bản sao đọc (Read Replicas)** | Tối đa 5 bản sao | **Tối đa 15 bản sao** | Không áp dụng (Tự động scale) |
| **Cơ chế mở rộng (Scaling)** | Chủ yếu mở rộng dọc (Vertical) | Mở rộng dọc + ngang cực nhanh | **Tự động mở rộng ngang (Horizontal)** |
| **Độ trễ truy xuất** | Vài mili-giây | Nhanh hơn 3–5 lần so với RDS gốc | **Dưới 10 mili-giây ở mọi quy mô** |
| **Bảo trì & Nâng cấp OS** | Bạn cần chọn khung giờ bảo trì | Tối thiểu, không gián đoạn | **Không cần bảo trì (Serverless)** |

---

## 🔥 Các chủ đề trọng tâm trong đề thi

### 1. Phân biệt RDS Multi-AZ vs Read Replicas (Bẫy đề thi kinh điển!)
```
MULTI-AZ (Mục đích: Sẵn sàng cao & Khắc phục sự cố - HA/DR)
├── Cơ chế sao chép ĐỒNG BỘ (Synchronous)
├── Tự động chuyển đổi dự phòng (Failover) dưới 2 phút
├── Chỉ nằm trong CÙNG MỘT REGION (khác Availability Zone)
├── Dùng chung 1 tên miền DNS Endpoint duy nhất
├── Máy Standby KHÔNG CHO PHÉP ĐỌC/TRUY VẤN DỮ LIỆU
└── Không giúp tăng tốc độ đọc của ứng dụng

READ REPLICAS (Mục đích: Tăng tải đọc - Read Scaling)
├── Cơ chế sao chép BẤT ĐỒNG BỘ (Asynchronous)
├── KHÔNG tự động Failover (khi master chết, phải bấm Promote thủ công)
├── Hỗ trợ đặt XUYÊN REGION (Cross-Region)
├── Mỗi Replica có một Endpoint DNS đọc riêng biệt
├── Ứng dụng kết nối trực tiếp vào để chạy các câu lệnh SELECT nặng
└── Giúp giảm tải triệt để cho máy chủ Master
```

**Khẩu quyết ghi nhớ**: Multi-AZ để SỐNG SÓT; Read Replica để TĂNG TỐC ĐỘ ĐỌC.

### 2. Các điểm độc quyền của Amazon Aurora
- **Hiệu năng**: Nhanh gấp 5 lần MySQL tiêu chuẩn và gấp 3 lần PostgreSQL tiêu chuẩn.
- **Lưu trữ phân tán**: Tự động nhân bản dữ liệu thành **6 bản sao trải rộng trên 3 AZ**; có khả năng chịu đựng việc mất hẳn 1 AZ + 1 máy nữa (tức hỏng 2 bản sao) mà vẫn ghi dữ liệu bình thường.
- **Aurora Serverless (v2)**: Tự động co giãn năng lực tính toán theo thời gian thực (ACU), tính tiền theo giây, giải pháp hoàn hảo cho ứng dụng có lưu lượng thất thường hoặc ngắt quãng.
- **Aurora Global Database**: 1 Region Master sao chép dữ liệu xuyên đại lục sang tối đa **10 Secondary Regions** với độ trễ dưới 1 giây, RTO dưới 1 phút.

### 3. Các khái niệm cốt lõi của DynamoDB
- **Partition Key**: Trường dữ liệu bắt buộc dùng để băm (hash) xác định phân vùng vật lý lưu trữ. Cần chọn trường có độ phân tán cao (High Cardinality) để tránh **Hot Partition**.
- **Global Secondary Index (GSI)**: Cho phép tạo khóa chính mới trên bất kỳ trường dữ liệu nào, có thể tạo thêm bất kỳ lúc nào sau khi bảng đã chạy.
- **Local Secondary Index (LSI)**: Dùng chung Partition Key nhưng đổi Sort Key khác, **bắt buộc phải tạo ngay lúc khởi tạo bảng** (không thể thêm sau).
- **DynamoDB Streams**: Ghi nhận toàn bộ biến động dữ liệu (thêm/sửa/xóa) trong 24h, thường dùng để kích hoạt AWS Lambda gửi email thông báo hoặc đồng bộ sang OpenSearch.

### 4. So sánh ElastiCache: Redis vs Memcached
- **Chọn REDIS trong các trường hợp**: Cần lưu trữ bền bỉ (Persistence), cần tính sẵn sàng cao Multi-AZ và tự động failover, cần cấu trúc dữ liệu phức tạp (Sorted Sets, Hash, List), cần tính năng Pub/Sub.
- **Chọn MEMCACHED trong trường hợp**: Ứng dụng đệm đơn giản (Key-Value thuần túy), yêu cầu kiến trúc đa luồng (Multi-threaded) để tận dụng tối đa CPU của máy chủ lớn.

---

## 💡 Các tình huống đề thi thực tế (Exam Scenarios)

### Tình huống 1: Giảm tải cho cơ sở dữ liệu quan hệ bị nghẽn đọc
- **Đề bài**: Cơ sở dữ liệu RDS MySQL bị quá tải CPU do hàng triệu người dùng liên tục truy vấn danh mục sản phẩm (thao tác Đọc chiếm 95%).
- ✅ **ĐÁP ÁN**: Thêm các **RDS Read Replicas** để san tải đọc hoặc đặt một cụm **Amazon ElastiCache** phía trước cơ sở dữ liệu để cache các kết quả truy vấn trùng lặp.

### Tình huống 2: Đảm bảo độ sẵn sàng cao nhất cho cơ sở dữ liệu khi một Data Center gặp sự cố
- **Đề bài**: Yêu cầu cơ sở dữ liệu phải tự động chuyển đổi sang máy chủ dự phòng trong vòng dưới 2 phút mà không làm thay đổi chuỗi kết nối (connection string) trong code ứng dụng.
- ✅ **ĐÁP ÁN**: Bật tính năng **RDS Multi-AZ Deployment**.

### Tình huống 3: Cơ sở dữ liệu NoSQL toàn cầu với khả năng đọc ghi ở nhiều lục địa
- **Đề bài**: Ứng dụng trò chơi di động toàn cầu cần người chơi tại Mỹ, Châu Âu và Châu Á đều có thể ghi và đọc dữ liệu hồ sơ với độ trễ dưới 1 giây.
- ✅ **ĐÁP ÁN**: Sử dụng **Amazon DynamoDB Global Tables** (Cơ chế Multi-Region Active-Active).

### Tình huống 4: Cần độ trễ ở mức micro-giây cho DynamoDB
- **Đề bài**: Bảng xếp hạng trực tuyến trong game yêu cầu tốc độ phản hồi cực nhanh ở cấp độ micro-giây cho hàng triệu lượt đọc mỗi giây.
- ✅ **ĐÁP ÁN**: Bật bộ nhớ đệm **DynamoDB Accelerator (DAX)**.

### Tình huống 5: Khôi phục dữ liệu về đúng thời điểm trước khi bị Drop Table nhầm
- **Đề bài**: Một lập trình viên lỡ tay chạy lệnh DROP TABLE nhầm vào lúc 14:23 chiều hôm qua.
- ✅ **ĐÁP ÁN**: Sử dụng tính năng **Point-in-Time Recovery (PITR)** của RDS Automated Backups để khôi phục cơ sở dữ liệu về đúng thời điểm 14:22.

---

## 🎯 Bài tập phản xạ nhanh (Tự kiểm tra)

1. Máy chủ Standby trong cấu hình RDS Multi-AZ có cho phép ứng dụng gửi truy vấn đọc (SELECT) vào không? ➜ **Đáp án: KHÔNG** (Chỉ dùng để dự phòng khi Master chết).
2. Số lượng Read Replicas tối đa mà Amazon Aurora hỗ trợ là bao nhiêu? ➜ **Đáp án: 15 bản sao**.
3. Công cụ nào giúp tăng tốc độ đọc của DynamoDB từ mili-giây xuống micro-giây? ➜ **Đáp án: DynamoDB Accelerator (DAX)**.
4. Giữa Redis và Memcached, giải pháp nào hỗ trợ lưu trữ bền bỉ và tính năng Multi-AZ? ➜ **Đáp án: Redis**.
5. Amazon Redshift được thiết kế tối ưu cho xử lý giao dịch hàng ngày (OLTP) hay xử lý phân tích dữ liệu lớn (OLAP)? ➜ **Đáp án: OLAP (Data Warehouse)**.
6. Thời gian lưu giữ tối đa của tính năng RDS Automated Backups là bao nhiêu ngày? ➜ **Đáp án: 35 ngày**.
