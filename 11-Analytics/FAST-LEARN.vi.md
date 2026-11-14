# ⚡ Học Nhanh - Dịch Vụ Phân Tích Dữ Liệu (Analytics Services)

> **Thời gian hoàn thành**: 45-60 phút | **Trọng số bài thi**: ~8-12%

## 🎯 Các Khái Niệm Bắt Buộc Phải Biết (5 Phút)

### Bộ Lựa Chọn Dịch Vụ Phân Tích (AREKGLQ)
```
TRUY VẤN SQL TRỰC TIẾP TRÊN S3? → Amazon Athena (Serverless SQL)
KHO DỮ LIỆU PHÂN TÍCH QUY MÔ LỚN? → Amazon Redshift (Petabyte-scale Data Warehouse)
TRÍCH XUẤT, BIẾN ĐỔI VÀ NẠP DỮ LIỆU? → AWS Glue (Serverless ETL)
TÌM KIẾM TOÀN VĂN & PHÂN TÍCH LOG? → Amazon OpenSearch Service (Elasticsearch)
XỬ LÝ DỮ LIỆU LỚN HADOOP / SPARK? → Amazon EMR (Elastic MapReduce)
PHÂN TÍCH DÒNG DỮ LIỆU THỜI GIAN THỰC? → Amazon Kinesis
XÂY DỰNG HỒ DỮ LIỆU VÀ PHÂN QUYỀN? → AWS Lake Formation (Data Lake)
BÁO CÁO & DASHBOARD ĐỒ HỌA BI? → Amazon QuickSight (Business Intelligence)
```

**Mẹo ghi nhớ**: *"Athena Asks, Redshift Reduces, EMR Executes, Kinesis Keeps streaming, Glue Glues, Lake Lakes, QuickSight Shows"*

---

## 📊 Bảng Tra Cứu Nhanh

### Ma trận So Sánh Các Dịch Vụ Phân Tích
| Dịch vụ | Loại hình | Ca sử dụng chính | Ngôn ngữ truy vấn | Serverless? |
|---|---|---|---|---|
| **Amazon Athena** | Truy vấn tương tác | Chạy SQL ad-hoc trên S3 | ANSI SQL | ✅ Có |
| **Amazon Redshift** | Kho dữ liệu (Data Warehouse) | OLAP, Báo cáo BI chuyên sâu | Chuẩn SQL (PostgreSQL) | ❌ Cần tạo cụm |
| **Amazon EMR** | Nền tảng Big Data | Chạy các job Apache Spark, Hadoop | Spark, Python, Scala, SQL | ❌ Cần tạo cụm |
| **AWS Glue** | Dịch vụ ETL | Tự động hóa chuẩn bị và biến đổi data | Python, Scala | ✅ Có |
| **Amazon OpenSearch** | Công cụ tìm kiếm & Log | Phân tích log, tìm kiếm từ khóa | Query DSL, SQL | ❌ Quản lý cluster |
| **Amazon QuickSight** | Công cụ BI & Dashboard | Báo cáo đồ họa, phân tích trực quan | Kéo thả trực quan | ✅ Có |

### So sánh Redshift vs Athena vs Amazon RDS
| Tiêu chí | Amazon Redshift | Amazon Athena | Amazon RDS |
|---|---|---|---|
| **Mục đích chính** | Kho dữ liệu phân tích (OLAP) | Truy vấn trực tiếp file trên S3 | Xử lý giao dịch nghiệp vụ (OLTP) |
| **Quy mô xử lý** | Hàng Petabyte | Hàng Exabyte | Hàng Terabyte |
| **Mô hình chi phí** | Theo giờ chạy cụm (Provisioned) | $5 / TB dữ liệu quét (Pay per query) | Theo giờ chạy DB instance |
| **Nạp dữ liệu** | Phải nạp dữ liệu vào bảng trước | Truy vấn trực tiếp tại chỗ (In-place) | Dữ liệu lưu trong bảng RDBMS |
| **Loại lưu trữ** | Lưu trữ theo cột (Columnar) | Phụ thuộc định dạng file S3 | Lưu trữ theo dòng (Row-based) |

---

## 🔥 Các Chủ Đề Nóng Thường Gặp Trong Đề Thi

### 1. Amazon Athena - Tối Ưu Chi Phí & Hiệu Năng
```
BẢN CHẤT: Truy vấn SQL Serverless trực tiếp trên S3 (Chi phí: $5/TB dữ liệu quét).

CÁC BIỆN PHÁP TỐI ƯU HÓA CHI PHÍ (CỰC KỲ QUAN TRỌNG TRONG PHÒNG THI):
1. Chuyển đổi định dạng dữ liệu sang dạng Columnar (Apache Parquet hoặc ORC):
   - Giúp giảm dung lượng quét lên tới 90-95% vì Athena chỉ đọc đúng các cột có trong câu lệnh SELECT.
2. Phân vùng dữ liệu (Partitioning):
   - Tổ chức đường dẫn S3 theo dạng: s3://bucket/data/year=2026/month=03/day=15/
   - Khi truy vấn có mệnh đề WHERE year='2026', Athena chỉ quét đúng thư mục đó, bỏ qua toàn bộ dữ liệu khác.
3. Nén dữ liệu (Compression): Nén bằng GZIP, Snappy, ZSTD để giảm dung lượng file lưu trên S3.
4. Tránh dùng lệnh SELECT * (Vì SELECT * sẽ buộc Athena quét toàn bộ các cột, gây tốn tiền).

MÔ HÌNH THIẾT KẾ PHỔ BIẾN:
S3 Data Lake → AWS Glue Crawler → Glue Data Catalog → Amazon Athena → Amazon QuickSight
```

---

### 2. Amazon Redshift & Redshift Spectrum
```
KIẾN TRÚC REDSHIFT:
├── Leader Node: Tiếp nhận kết nối client SQL, phân tích và lập kế hoạch thực thi truy vấn.
└── Compute Nodes: Thực thi song song (MPP) và lưu trữ dữ liệu theo từng khối cột.

TÍNH NĂNG REDSHIFT SPECTRUM:
- Cho phép mở rộng sức mạnh của Redshift để truy vấn trực tiếp hàng Exabyte dữ liệu dạng mở (Parquet, CSV) trên Amazon S3 mà KHÔNG CẦN phải thực hiện lệnh nạp dữ liệu (COPY) vào ổ đĩa của Redshift.
- Hỗ trợ câu lệnh SQL kết hợp (JOIN) trực tiếp giữa một bảng nội bộ trong Redshift và một bảng lưu trên S3.
- Tính phí Spectrum: $5 trên mỗi 1 TB dữ liệu quét từ S3 (tương tự Athena).
```

---

### 3. AWS Glue - Thành Phần & Cơ Chế Hoạt Động
```
CÁC THÀNH PHẦN CHÍNH:
├── Glue Data Catalog: Kho lưu trữ siêu dữ liệu (Metadata Repository) tập trung lưu trữ định nghĩa bảng, schema và phân vùng cho toàn bộ Data Lake.
├── Glue Crawlers: Các tiến trình tự động dò quét các bucket S3, xác định định dạng file, suy luận kiểu dữ liệu và tự động tạo/cập nhật bảng trong Data Catalog.
└── Glue ETL Jobs: Các tác vụ chuyển đổi dữ liệu viết bằng Python hoặc Scala chạy trên nền Apache Spark phân tán serverless.

BOOKMARK MEMORY:
- Tính năng ghi nhớ trạng thái giúp Glue ETL Job chỉ xử lý dữ liệu mới được thêm vào kể từ lần chạy trước, tránh xử lý trùng lặp dữ liệu cũ.
```

---

### 4. Amazon EMR (Elastic MapReduce)
```
CÁC LOẠI NODE TRONG CỤM EMR:
├── Master Node: Quản lý cụm, điều phối tác vụ (bắt buộc chạy On-Demand hoặc Reserved).
├── Core Node: Chạy tác vụ tính toán VÀ lưu trữ dữ liệu HDFS (hạn chế dùng Spot để tránh mất dữ liệu HDFS).
└── Task Node: CHỈ chạy tác vụ tính toán, KHÔNG lưu trữ dữ liệu HDFS.
    └── RẤT LÝ TƯỞNG ĐỂ DÙNG EC2 SPOT INSTANCES (Tiết kiệm tới 90% chi phí).

EMRFS:
- Cho phép sử dụng Amazon S3 làm hệ thống tệp tin thay thế HDFS, giúp cụm EMR có thể tắt/bật linh hoạt mà không lo mất dữ liệu.
```

---

## 💡 Các Tình Huống Kinh Điển Trong Đề Thi (Common Scenarios)

### Tình huống 1: Truy vấn SQL trên file log CloudTrail/VPC Flow Logs lưu trong S3
**Câu hỏi**: Đội ngũ bảo mật cần chạy các truy vấn SQL bất chợt (ad-hoc) trên các file log JSON/CSV trong S3 mà không muốn thiết lập hay duy trì bất kỳ máy chủ nào.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **Amazon Athena**.

### Tình huống 2: Kho dữ liệu phân tích tập trung cấp Petabyte cho doanh nghiệp
**Câu hỏi**: Doanh nghiệp cần xây dựng hệ thống Business Intelligence phân tích hành vi mua sắm trên hàng Petabyte dữ liệu có cấu trúc với hiệu năng cao.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **Amazon Redshift**.

### Tình huống 3: Tối ưu hóa chi phí truy vấn Athena đang tăng quá cao
**Câu hỏi**: Chi phí truy vấn dữ liệu hàng tháng trên Amazon Athena đang vượt ngân sách.  
**✅ ĐÁP ÁN ĐÚNG**: Chuyển đổi định dạng tệp tin từ CSV/JSON sang **Apache Parquet hoặc ORC**, thực hiện **nén dữ liệu (Snappy/GZIP)** và **phân vùng theo thời gian (Partitioning)**.

### Tình huống 4: Tự động hóa chuẩn bị dữ liệu và nạp vào Redshift hàng đêm
**Câu hỏi**: Cần một giải pháp serverless tự động trích xuất các file CSV từ S3, làm sạch/chuyển đổi định dạng và nạp vào Amazon Redshift vào lúc nửa đêm.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **AWS Glue ETL Job** kết hợp lịch trình tự động (Scheduled Trigger).

### Tình huống 5: Tìm kiếm toàn văn (Full-Text Search) và phân tích log thời gian thực
**Câu hỏi**: Ứng dụng web cần tính năng tìm kiếm sản phẩm thông minh và đội DevOps cần phân tích tập trung log ứng dụng với giao diện Kibana.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **Amazon OpenSearch Service**.

### Tình huống 6: Truy vấn kết hợp dữ liệu giữa Redshift và tệp lịch sử trên S3
**Câu hỏi**: Dữ liệu giao dịch 1 năm gần nhất lưu trong Redshift, còn dữ liệu 5 năm trước lưu dưới dạng file nén trên S3. Cần một câu lệnh SQL để truy vấn gộp cả 2 nguồn này.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **Redshift Spectrum**.

---

## 🚀 Ôn Tập Nhanh Trong 5 Phút (Quick Review)

### Cây Quyết Định Lựa Chọn Dịch Vụ Phân Tích
```
1. Bạn muốn làm gì với dữ liệu?
   - Truy vấn SQL tương tác trực tiếp trên S3 mà không cần nạp → Chọn Amazon Athena.
   - Kho dữ liệu phân tích phức tạp, báo cáo OLAP quy mô Petabyte → Chọn Amazon Redshift.
   - Xử lý dữ liệu lớn bằng Apache Spark, Hadoop, Presto → Chọn Amazon EMR.
   - Chuẩn bị dữ liệu, trích xuất và biến đổi (ETL) serverless → Chọn AWS Glue.
   - Tìm kiếm toàn văn và phân tích log với Kibana → Chọn Amazon OpenSearch.
   - Tạo biểu đồ, đồ thị báo cáo trực quan cho ban giám đốc → Chọn Amazon QuickSight.
   - Phân quyền chi tiết cho hồ dữ liệu (Data Lake) trên S3 → Chọn AWS Lake Formation.

2. Đối với Amazon Athena:
   - Dùng định dạng Parquet/ORC để tiết kiệm 90% chi phí quét.
   - Phân vùng thư mục S3 theo ngày tháng để tối ưu thời gian truy vấn.
```

---

## 🎯 Kiểm Tra Nhanh Trước Khi Làm Đề

1. Cách rẻ nhất và nhanh nhất để chạy SQL trên các file S3 là gì? ➜ **Amazon Athena**
2. Hai định dạng tệp tin tối ưu nhất cho Athena là gì? ➜ **Apache Parquet và ORC (Lưu trữ theo cột)**
3. Amazon Redshift là hệ cơ sở dữ liệu dạng nào? ➜ **Kho dữ liệu phân tích (OLAP / Data Warehouse)**
4. Dịch vụ ETL nào hoàn toàn serverless trên AWS? ➜ **AWS Glue**
5. Tính năng nào cho phép Redshift truy vấn trực tiếp dữ liệu trên S3 mà không cần nạp vào bảng? ➜ **Redshift Spectrum**
6. Loại node nào trong cụm Amazon EMR nên sử dụng EC2 Spot Instances để tối ưu chi phí? ➜ **Task Nodes**
7. Tên của bộ nhớ đệm in-memory tính toán siêu tốc trong Amazon QuickSight là gì? ➜ **SPICE Engine**
8. Dịch vụ nào quản lý tập trung phân quyền bảo mật cấp dòng và cột cho Data Lake? ➜ **AWS Lake Formation**
