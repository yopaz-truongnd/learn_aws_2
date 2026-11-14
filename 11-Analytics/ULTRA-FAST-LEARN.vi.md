# 11: Dịch vụ Phân Tích Dữ Liệu (Analytics Services) - Tóm tắt Siêu Tốc 🚀

## Amazon Athena
- Dịch vụ truy vấn **SQL Serverless** trực tiếp trên tệp tin lưu trong **Amazon S3**.
- **Tính phí theo dung lượng quét**: $5 trên mỗi 1 TB dữ liệu quét (TB scanned).
- **Hoàn toàn không cần máy chủ hay hạ tầng**: Tự động mở rộng song song.
- Sử dụng chuẩn **ANSI SQL** (dựa trên engine Presto/Trino).
- Định dạng dữ liệu hỗ trợ: CSV, JSON, Apache Parquet, ORC, Avro.

### Tối ưu Hiệu năng và Tiết kiệm Chi phí trên Athena
- **Phân vùng dữ liệu (Partitioning)**: Chia theo cấu trúc thư mục (ví dụ `/year=2026/month=03/day=15/`) giúp Athena chỉ quét các phân vùng cần thiết, giảm chi phí quét tới 90%.
- **Chuyển sang định dạng Columnar**: Dùng **Parquet** hoặc **ORC** (lưu trữ theo cột và nén cao), Athena chỉ đọc đúng các cột được `SELECT`, tiết kiệm chi phí khủng khiếp.
- **Nén dữ liệu**: GZIP, Snappy, ZSTD.
- **Gộp file nhỏ**: Athena xử lý tối ưu nhất với các file có kích thước từ 128 MB trở lên.
- **Federated Queries**: Truy vấn kết hợp dữ liệu giữa S3, RDS, DynamoDB thông qua đầu nối Lambda Connector.

---

## Dịch vụ Truyền Dữ liệu Amazon Kinesis

### Kinesis Data Streams (KDS)
- Truyền phát dữ liệu theo **thời gian thực (Real-time)** với độ trễ < 1 giây.
- Thời gian lưu giữ (Retention): Từ 1 đến 365 ngày (có thể phát lại - Replay dữ liệu).
- **Shards**: Đơn vị tính dung lượng (1 MB/s ghi, 2 MB/s đọc).
- Hỗ trợ nhiều Consumer cùng đọc dữ liệu độc lập (Enhanced Fan-Out).

### Kinesis Data Firehose
- Tự động nạp dòng dữ liệu vào kho lưu trữ (**Near Real-Time** với bộ đệm tối thiểu 60 giây).
- Tự động co giãn (Serverless, không cần quản lý Shard).
- Nạp trực tiếp vào: **Amazon S3, Amazon Redshift, Amazon OpenSearch Service, Splunk, HTTP Endpoints**.
- Hỗ trợ biến đổi dữ liệu (Transform) thông qua AWS Lambda và tự động chuyển đổi sang định dạng Parquet/ORC.

### Kinesis Data Analytics
- Chạy các câu lệnh **SQL theo thời gian thực** trực tiếp trên luồng dữ liệu streaming của Kinesis Streams hoặc Firehose để tạo metric hoặc phát hiện dị thường tức thì.

---

## Amazon EMR (Elastic MapReduce)
- Nền tảng xử lý dữ liệu lớn (**Big Data**) phân tán chạy các framework mã nguồn mở hàng đầu: **Apache Spark, Hadoop, HBase, Presto, Flink, Hive**.
- **Kiến trúc cụm node (Cluster Architecture)**:
  - **Master Node**: Điều phối và quản lý toàn bộ cụm.
  - **Core Node**: Vừa chạy tác vụ tính toán vừa lưu trữ dữ liệu HDFS (không nên dùng Spot Instance cho Core Node để tránh mất dữ liệu).
  - **Task Node**: Chỉ thực hiện tính toán, không lưu dữ liệu $\rightarrow$ **Cực kỳ lý tưởng để dùng EC2 Spot Instances** giúp tiết kiệm chi phí lên tới 90%.
- **Lưu trữ EMRFS**: Cho phép tách biệt lớp tính toán và lưu trữ dữ liệu trực tiếp trên Amazon S3 giá rẻ.

---

## AWS Glue
- Dịch vụ **ETL Serverless** (Extract, Transform, Load) được quản lý hoàn toàn.
- **Glue Data Catalog**: Kho lưu trữ siêu dữ liệu (Metadata Repository) trung tâm (lưu định nghĩa bảng, kiểu dữ liệu, phân vùng) dùng chung cho Athena, Redshift Spectrum, EMR.
- **Glue Crawlers**: Bộ dò tự động quét các file trong S3/RDS để phát hiện cấu trúc schema và tự động cập nhật vào Data Catalog.
- **Glue ETL Jobs**: Chạy các tác vụ biến đổi dữ liệu bằng Apache Spark (mã Python hoặc Scala).

---

## Amazon Redshift
- Dịch vụ **Kho dữ liệu đám mây (Cloud Data Warehouse)** cho xử lý phân tích trực tuyến (**OLAP**).
- Kiến trúc lưu trữ theo cột (**Columnar Storage**) kết hợp xử lý song song quy mô lớn (**MPP - Massively Parallel Processing**).
- Khả năng mở rộng tới hàng Petabyte.
- **Redshift Spectrum**: Cho phép chạy truy vấn SQL trực tiếp trên hàng Exabyte dữ liệu dạng mở (Parquet, CSV) lưu trên S3 mà **không cần nạp (load) dữ liệu vào cụm Redshift**.

---

## Amazon QuickSight
- Dịch vụ **Business Intelligence (BI)** Serverless trên nền tảng đám mây.
- Tạo báo cáo trực quan, đồ thị, Dashboard tương tác và nhúng vào ứng dụng web.
- **SPICE Engine**: Bộ nhớ đệm in-memory siêu tốc (Super-fast, Parallel, In-memory Calculation Engine).
- Tích hợp tính năng **ML Insights**: Tự động phát hiện bất thường, dự báo xu hướng tương lai và tóm tắt số liệu bằng ngôn ngữ tự nhiên.

---

## Amazon OpenSearch Service (Trước đây là Amazon Elasticsearch)
- Dịch vụ tìm kiếm và phân tích nhật ký phân tán.
- Chuyên dụng cho: **Phân tích Log thời gian thực, tìm kiếm toàn văn (Full-Text Search), giám sát bảo mật SIEM**.
- Đi kèm công cụ trực quan hóa **OpenSearch Dashboards (Kibana)**.

---

## AWS Lake Formation
- Dịch vụ giúp thiết lập một Hồ dữ liệu (**Data Lake**) an toàn trên Amazon S3 chỉ trong vài ngày.
- Cung cấp cơ chế **phân quyền tập trung chi tiết tới cấp độ dòng và cột (Row and Column-level Security)** cho người dùng và các dịch vụ truy vấn (Athena, Redshift).

---

## Amazon MSK (Managed Streaming for Apache Kafka)
- Dịch vụ Apache Kafka được AWS quản lý toàn diện.
- Giải pháp thay thế Kinesis khi doanh nghiệp đã có sẵn ứng dụng viết trên nền tảng Apache Kafka mã nguồn mở.

---

## AWS Batch
- Dịch vụ điều phối và chạy hàng trăm nghìn tác vụ xử lý theo lô (**Batch Computing**) ở bất kỳ quy mô nào.
- Tự động cấp phát và mở rộng hạ tầng EC2 hoặc Spot Instances dựa trên số lượng job trong hàng đợi.

---

## Mẹo Nhanh Làm Bài Thi (Quick Exam Tips)
- Truy vấn SQL trực tiếp trên file S3 mà không cần server $\rightarrow$ Chọn **Amazon Athena**.
- Muốn giảm chi phí Athena $\rightarrow$ Chuyển file sang định dạng **Parquet/ORC** và phân vùng **Partitioning**.
- Cần tự động phát hiện schema trên S3 $\rightarrow$ Dùng **AWS Glue Crawler** ghi vào **Glue Data Catalog**.
- Cần kho dữ liệu phân tích quy mô Petabyte với SQL $\rightarrow$ Chọn **Amazon Redshift**.
- Cần truy vấn S3 từ Redshift mà không cần load $\rightarrow$ Chọn **Redshift Spectrum**.
- Cần Dashboard đồ họa BI có tính năng ML $\rightarrow$ Chọn **Amazon QuickSight**.
- Chạy Apache Spark / Hadoop phân tán lớn $\rightarrow$ Chọn **Amazon EMR** (dùng Spot cho Task Nodes).
- Nạp luồng dữ liệu tự động vào S3/Redshift/OpenSearch không cần code $\rightarrow$ Chọn **Kinesis Data Firehose**.
