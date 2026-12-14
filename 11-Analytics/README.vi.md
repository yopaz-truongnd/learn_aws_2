# Module 11: Dịch Vụ Phân Tích Dữ Liệu (Analytics)

## Tổng Quan
AWS có bộ dịch vụ phân tích đầy đủ để thu thập, xử lý, phân tích và trực quan hoá dữ liệu ở mọi quy mô. Module này trình bày các dịch vụ analytics chính cần cho chứng chỉ Solutions Architect.

## Mục Tiêu Học Tập
- Truy vấn dữ liệu trong S3 bằng Amazon Athena
- Xử lý dữ liệu streaming bằng Amazon Kinesis
- Chạy các framework big data bằng Amazon EMR
- Xây pipeline ETL bằng AWS Glue
- Tạo biểu đồ, dashboard bằng Amazon QuickSight
- Hiểu kiến trúc data lake trên AWS

---

## 1. Amazon Athena

### Amazon Athena là gì?
- **Dịch vụ truy vấn tương tác kiểu serverless**
- Truy vấn dữ liệu trong S3 bằng SQL chuẩn
- Trả tiền theo truy vấn (lượng dữ liệu bị quét)
- Không phải quản lý hạ tầng
- Tích hợp với AWS Glue Data Catalog

### Tính năng chính
- **Serverless**: không phải cấp hay quản lý server
- **Pay-per-Query**: tính theo dữ liệu quét ($5 mỗi TB)
- **SQL chuẩn**: tuân theo ANSI SQL (dùng Presto)
- **Nhanh**: hiệu năng truy vấn tương tác
- **Linh hoạt**: truy vấn dữ liệu có cấu trúc, bán cấu trúc và phi cấu trúc

### Kiến trúc Athena

```
┌────────────────────────────────────────────────────────────┐
│                     Amazon Athena                          │
│                                                            │
│  ┌──────────────┐         ┌─────────────────────────┐    │
│  │   SQL Query  │────────►│   Query Engine (Presto)  │    │
│  └──────────────┘         └─────────────────────────┘    │
│                                    │                       │
└────────────────────────────────────┼───────────────────────┘
                                     │
                    ┌────────────────┴────────────────┐
                    │                                 │
              ┌─────▼──────┐                   ┌─────▼──────┐
              │   AWS      │                   │  Amazon S3 │
              │   Glue     │                   │   Data     │
              │  Catalog   │                   │   Buckets  │
              └────────────┘                   └────────────┘
```

### Định dạng dữ liệu được hỗ trợ
- **CSV**
- **JSON**
- **Apache Parquet** ⭐ (dạng cột, hiệu năng tốt nhất)
- **Apache ORC** ⭐ (dạng cột, đã tối ưu)
- **Apache Avro**
- **TSV**
- **File text với ký tự phân tách tự chọn**

### Tạo bảng trong Athena

**Dùng DDL (Data Definition Language):**
```sql
CREATE EXTERNAL TABLE IF NOT EXISTS sales (
  sale_id INT,
  product_name STRING,
  sale_date DATE,
  amount DOUBLE,
  region STRING
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
LOCATION 's3://my-bucket/sales-data/'
TBLPROPERTIES ('skip.header.line.count'='1');
```

**Dùng AWS Glue Crawler:**
- Tự động phát hiện schema
- Tạo bảng trong Glue Data Catalog
- Truy vấn Athena dùng Glue Catalog

### Ví dụ truy vấn

**SELECT cơ bản:**
```sql
SELECT region, SUM(amount) as total_sales
FROM sales
WHERE sale_date >= DATE '2024-01-01'
GROUP BY region
ORDER BY total_sales DESC;
```

**Truy vấn dữ liệu đã phân vùng:**
```sql
SELECT *
FROM sales
WHERE year='2024' AND month='01'
LIMIT 100;
```

**Join nhiều bảng:**
```sql
SELECT s.product_name, p.category, SUM(s.amount) as revenue
FROM sales s
JOIN products p ON s.product_id = p.product_id
GROUP BY s.product_name, p.category;
```

### Partition để tăng hiệu năng

**Vì sao phải partition?**
- Giảm lượng dữ liệu quét mỗi truy vấn
- Giảm chi phí (trả theo TB quét)
- Truy vấn nhanh hơn

**Cách tổ chức partition:**
```
s3://my-bucket/sales-data/
  ├── year=2024/
  │   ├── month=01/
  │   │   ├── day=01/
  │   │   │   └── data.parquet
  │   │   └── day=02/
  │   │       └── data.parquet
  │   └── month=02/
  │       └── day=01/
  │           └── data.parquet
```

**Tạo bảng có partition:**
```sql
CREATE EXTERNAL TABLE sales_partitioned (
  sale_id INT,
  product_name STRING,
  amount DOUBLE
)
PARTITIONED BY (year STRING, month STRING, day STRING)
STORED AS PARQUET
LOCATION 's3://my-bucket/sales-data/';
```

**Thêm partition:**
```sql
-- Add single partition
ALTER TABLE sales_partitioned 
ADD PARTITION (year='2024', month='01', day='01')
LOCATION 's3://my-bucket/sales-data/year=2024/month=01/day=01/';

-- Or use MSCK REPAIR to auto-discover partitions
MSCK REPAIR TABLE sales_partitioned;
```

### Tối ưu hiệu năng

**1. Dùng định dạng cột:**
- Parquet hoặc ORC thay cho CSV/JSON
- Quét ít hơn 30-90% dữ liệu
- Nén tốt hơn

**2. Nén dữ liệu:**
- Nén bằng Gzip, Snappy hoặc LZO
- Giảm chi phí lưu trữ và quét

**3. Partition dữ liệu:**
- Tổ chức theo các trường hay truy vấn
- year, month, day, region...

**4. Tối ưu kích thước file:**
- Nhắm 128 MB - 1 GB mỗi file
- Tránh quá nhiều file nhỏ

**5. Chỉ chọn cột cần thiết:**
```sql
-- Good: Select only needed columns
SELECT product_name, amount FROM sales;

-- Bad: Select all columns
SELECT * FROM sales;
```

**6. Lọc sớm:**
```sql
-- Use WHERE clause to limit data scanned
SELECT * FROM sales 
WHERE year='2024' AND month='01';
```

### Athena Workgroup
- **Tách truy vấn và chi phí** theo team/dự án
- Đặt giới hạn và ngưỡng dữ liệu sử dụng
- Bắt buộc mã hoá kết quả truy vấn
- Theo dõi metric theo từng workgroup

**Tạo workgroup:**
- Chỉ định vị trí S3 cho kết quả
- Bật mã hoá kết quả truy vấn
- Đặt giới hạn dữ liệu quét
- Cấu hình CloudWatch metric

### Lưu kết quả truy vấn
- Kết quả lưu trong S3 bucket
- Đặt vị trí lưu theo workgroup
- Mã hoá được (SSE-S3, SSE-KMS)
- Tự giữ 45 ngày (cấu hình được)

### Tích hợp với AWS Glue
- **Glue Data Catalog**: kho metadata tập trung
- **Glue Crawler**: tự phát hiện schema
- **Glue ETL**: chuẩn bị dữ liệu cho Athena truy vấn

### Trường hợp dùng
1. **Truy vấn ad-hoc**: business intelligence, phân tích log
2. **Phân tích data lake**: truy vấn dữ liệu trong data lake trên S3
3. **Phân tích log**: VPC Flow Logs, log CloudTrail, log ALB
4. **Báo cáo kinh doanh**: lập báo cáo từ dữ liệu S3
5. **Phân tích chi phí**: truy vấn AWS Cost and Usage Reports

### Giá
- **$5.00 mỗi TB dữ liệu quét**
- Không tính phí câu lệnh DDL (CREATE, ALTER, DROP)
- Giảm chi phí nhờ nén và định dạng cột
- Truy vấn bị huỷ vẫn tính theo dữ liệu đã quét

### Mẹo Thi
✅ **Serverless và dùng SQL**: không hạ tầng, truy vấn SQL chuẩn

✅ **Trả theo TB quét**: tối ưu bằng partition, nén, định dạng cột

✅ **Nguồn là S3**: truy vấn trực tiếp dữ liệu trong S3

✅ **Tích hợp Glue**: dùng Glue Catalog làm metadata

✅ **Định dạng hỗ trợ**: CSV, JSON, Parquet, ORC, Avro

---

## 2. Amazon Kinesis

### Amazon Kinesis là gì?
- **Nền tảng truyền dữ liệu streaming theo thời gian thực**
- Thu thập, xử lý và phân tích dữ liệu streaming
- Mở rộng tốt và bền vững
- Nhiều dịch vụ cho nhiều nhu cầu

### Tổng quan các dịch vụ Kinesis

| Dịch vụ | Mục đích | Trường hợp dùng |
|---------|----------|-----------------|
| **Kinesis Data Streams** | Truyền dữ liệu thời gian thực | Ứng dụng xử lý tự viết |
| **Kinesis Data Firehose** | Nạp dữ liệu streaming vào AWS | Đẩy dễ dàng vào S3, Redshift, OpenSearch |
| **Kinesis Data Analytics** | Phân tích thời gian thực bằng SQL | Dashboard, metric thời gian thực |
| **Kinesis Video Streams** | Truyền dữ liệu video | Phân tích video, ML |

---

### 2.1 Amazon Kinesis Data Streams

**Đây là gì?**
- **Dịch vụ truyền dữ liệu streaming thời gian thực**
- Thu và lưu dữ liệu streaming
- Xây ứng dụng xử lý riêng
- Bền vững, mở rộng và co giãn tốt

**Kiến trúc:**
```
┌──────────────┐         ┌─────────────────────┐         ┌──────────────┐
│  Producers   │────────►│  Kinesis Data       │────────►│  Consumers   │
│              │         │  Stream (Shards)    │         │              │
│ - Apps       │         │                     │         │ - Lambda     │
│ - IoT        │         │  Shard 1 │ Shard 2 │         │ - EC2        │
│ - Logs       │         │  Shard 3 │ Shard 4 │         │ - KCL Apps   │
└──────────────┘         └─────────────────────┘         └──────────────┘
```

**Khái niệm chính:**

**Shard:**
- Đơn vị dung lượng cơ bản
- Mỗi shard cung cấp:
  - **Ghi**: 1 MB/giây hoặc 1.000 record/giây
  - **Đọc**: 2 MB/giây hoặc 5 transaction/giây (với GetRecords)
- Mở rộng bằng cách thêm/bớt shard

**Record:**
- Khối dữ liệu (tối đa 1 MB)
- Partition key (quyết định shard)
- Sequence number (mã định danh duy nhất)

**Thời gian lưu:**
- Mặc định: 24 giờ
- Kéo dài tới 365 ngày (tính thêm phí)

**Producer (nguồn dữ liệu):**
- AWS SDK
- Kinesis Producer Library (KPL)
- Kinesis Agent
- CloudWatch Logs
- Thiết bị IoT
- Thư viện bên thứ ba

**Consumer (xử lý dữ liệu):**
- AWS Lambda
- Kinesis Data Analytics
- Kinesis Data Firehose
- EC2 instance dùng KCL (Kinesis Client Library)
- Ứng dụng tự viết

**Partition Key:**
- Quyết định shard nào nhận record
- Cùng partition key → cùng shard (giữ thứ tự)
- Dùng key có nhiều giá trị khác nhau để chia đều tải

**Chế độ dung lượng:**

**Provisioned Mode:**
- Tự quản lý số shard
- Chi phí dự đoán được
- Trả theo shard-giờ

**On-Demand Mode:**
- Tự động mở rộng
- Trả theo GB dữ liệu vào/ra
- Phù hợp workload khó đoán

**Trường hợp dùng:**
- Xử lý log và sự kiện thời gian thực
- Nạp dữ liệu IoT
- Phân tích clickstream
- Metric và giám sát thời gian thực

---

### 2.2 Amazon Kinesis Data Firehose

**Đây là gì?**
- **Dịch vụ quản lý hoàn toàn để nạp dữ liệu streaming**
- Không cần viết code
- Tự động mở rộng
- Giao gần thời gian thực (độ trễ tối thiểu 60 giây)

**Kiến trúc:**
```
┌──────────────┐       ┌────────────────────┐       ┌─────────────────┐
│  Producers   │──────►│ Kinesis Firehose   │──────►│  Destinations   │
│              │       │                    │       │                 │
│ - Apps       │       │ - Transform (opt)  │       │ - S3            │
│ - IoT        │       │ - Buffer           │       │ - Redshift      │
│ - Logs       │       │ - Compress         │       │ - OpenSearch    │
│ - Kinesis    │       │ - Encrypt          │       │ - Splunk        │
└──────────────┘       └────────────────────┘       │ - HTTP endpoint │
                                                     └─────────────────┘
```

**Tính năng chính:**

**Tự động mở rộng:**
- Không phải cấp dung lượng
- Tự scale theo throughput

**Biến đổi dữ liệu:**
- Dùng Lambda để biến đổi trước khi giao
- Chuyển định dạng (JSON sang Parquet/ORC)
- Làm giàu, lọc dữ liệu

**Buffering (gom đệm):**
- Kích thước buffer: 1 MB - 128 MB
- Khoảng thời gian: 60 - 900 giây
- Giao khi chạm một trong hai ngưỡng

**Nén:**
- GZIP, ZIP, Snappy hoặc Snappy tương thích Hadoop
- Giảm chi phí lưu trữ

**Đích được hỗ trợ:**
- **Amazon S3**
- **Amazon Redshift** (qua lệnh COPY từ S3)
- **Amazon OpenSearch Service**
- **Splunk**
- **HTTP endpoint**
- **Dịch vụ bên thứ ba** (Datadog, New Relic, MongoDB)

**Ví dụ biến đổi dữ liệu:**
```python
import base64
import json

def lambda_handler(event, context):
    output = []
    for record in event['records']:
        # Decode data
        payload = base64.b64decode(record['data'])
        data = json.loads(payload)
        
        # Transform data
        transformed = {
            'timestamp': data['timestamp'],
            'value': data['value'] * 2  # Example transformation
        }
        
        # Encode result
        output_record = {
            'recordId': record['recordId'],
            'result': 'Ok',
            'data': base64.b64encode(json.dumps(transformed).encode())
        }
        output.append(output_record)
    
    return {'records': output}
```

**Firehose và Data Streams:**

| Tính năng | Data Streams | Firehose |
|-----------|-------------|----------|
| **Độ phức tạp** | Kiểm soát nhiều, tự viết code | Quản lý hoàn toàn, không code |
| **Độ trễ** | Thời gian thực (70-200 ms) | Gần thời gian thực (tối thiểu 60s) |
| **Mở rộng** | Thủ công hoặc on-demand | Tự động |
| **Thời gian lưu** | 24 giờ - 365 ngày | Không lưu |
| **Consumer** | Ứng dụng tự viết | Đích định sẵn |
| **Chi phí** | Theo shard-giờ | Theo GB nạp vào |

**Trường hợp dùng:**
- Đẩy dữ liệu vào data lake trên S3
- Nạp vào Redshift hoặc OpenSearch
- Gửi log tới Splunk
- Biến đổi rồi giao dữ liệu streaming

---

### 2.3 Amazon Kinesis Data Analytics

**Đây là gì?**
- **Phân tích thời gian thực trên dữ liệu streaming**
- Dùng SQL hoặc Apache Flink
- Serverless, tự động mở rộng
- Phân tích dữ liệu từ Data Streams hoặc Firehose

**Kiến trúc:**
```
┌─────────────────┐      ┌──────────────────────┐      ┌──────────────┐
│  Input Stream   │─────►│  Kinesis Analytics   │─────►│   Output     │
│                 │      │                      │      │              │
│ - Data Streams  │      │  - SQL Queries       │      │ - Lambda     │
│ - Firehose      │      │  - Flink Apps        │      │ - S3         │
│                 │      │  - Windowing         │      │ - Kinesis    │
└─────────────────┘      └──────────────────────┘      │ - Firehose   │
                                                        └──────────────┘
```

**Hai engine:**

**1. Ứng dụng SQL:**
- Dùng SQL chuẩn để truy vấn dữ liệu streaming
- Hàm cửa sổ (tumbling, sliding, session)
- Tổng hợp, lọc, join
- Dễ dùng cho phân tích đơn giản

**2. Ứng dụng Apache Flink:**
- Xử lý luồng nâng cao
- Code Java hoặc Scala
- Tính toán có trạng thái
- Xử lý sự kiện phức tạp

**Ví dụ SQL:**
```sql
-- Create input stream
CREATE OR REPLACE STREAM "DESTINATION_SQL_STREAM" (
    ticker_symbol VARCHAR(4),
    avg_price DOUBLE,
    event_time TIMESTAMP
);

-- Compute average price per ticker in 1-minute windows
CREATE OR REPLACE PUMP "STREAM_PUMP" AS 
INSERT INTO "DESTINATION_SQL_STREAM"
SELECT STREAM 
    ticker_symbol,
    AVG(price) AS avg_price,
    ROWTIME AS event_time
FROM "SOURCE_SQL_STREAM_001"
GROUP BY 
    ticker_symbol,
    STEP("SOURCE_SQL_STREAM_001".ROWTIME BY INTERVAL '1' MINUTE);
```

**Khái niệm cửa sổ (windowing):**

**Tumbling Window:**
- Kích thước cố định, không chồng lấn
- Ví dụ: cửa sổ 1 phút

**Sliding Window:**
- Kích thước cố định, có chồng lấn
- Ví dụ: cửa sổ 1 phút, trượt mỗi 30 giây

**Session Window:**
- Kích thước thay đổi theo hoạt động
- Khoảng lặng sẽ mở cửa sổ mới

**Trường hợp dùng:**
- Dashboard thời gian thực
- Metric và KPI thời gian thực
- Phát hiện bất thường thời gian thực
- Bảng xếp hạng trực tiếp (game)
- ETL thời gian thực

---

### 2.4 Amazon Kinesis Video Streams

**Đây là gì?**
- **Thu, xử lý và lưu luồng video**
- Nạp video an toàn từ hàng triệu thiết bị
- Machine learning và xử lý video

**Trường hợp dùng:**
- Camera an ninh nhà thông minh
- Tự động hoá công nghiệp
- Ứng dụng computer vision
- Phân tích video bằng ML

---

## 3. Amazon EMR (Elastic MapReduce)

### Amazon EMR là gì?
- **Framework Hadoop được quản lý**
- Xử lý lượng dữ liệu khổng lồ
- Chạy framework big data (Spark, Hadoop, HBase, Presto, Flink)
- Tiết kiệm và mở rộng được

### Tính năng chính
- **Cluster được quản lý**: tự cấp phát và cấu hình
- **Mở rộng**: thêm/bớt instance linh động
- **Linh hoạt**: chạy trên EC2, EKS hoặc Outposts
- **Tiết kiệm**: dùng Spot Instance cho task node
- **Tích hợp**: làm việc với S3, DynamoDB, Redshift

### Kiến trúc EMR

```
┌──────────────────────────────────────────────────────┐
│                   EMR Cluster                        │
│                                                      │
│  ┌────────────────┐                                 │
│  │  Master Node   │  (Manage cluster, YARN)         │
│  └────────────────┘                                 │
│          │                                           │
│  ┌───────┴────────┐                                 │
│  │                │                                  │
│  ▼                ▼                                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │   Core   │  │   Core   │  │   Core   │          │
│  │   Node   │  │   Node   │  │   Node   │          │
│  └──────────┘  └──────────┘  └──────────┘          │
│  (HDFS + Compute)                                   │
│                                                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │   Task   │  │   Task   │  │   Task   │          │
│  │   Node   │  │   Node   │  │   Node   │          │
│  └──────────┘  └──────────┘  └──────────┘          │
│  (Compute only - optional)                          │
└──────────────────────────────────────────────────────┘
```

### Loại node

**Master Node:**
- Quản lý cluster
- Điều phối việc phân chia dữ liệu và task
- Theo dõi trạng thái task
- Giám sát sức khoẻ cluster
- **Quan trọng**: là điểm chết đơn lẻ (dùng multi-master để HA)

**Core Node:**
- Chạy task và lưu dữ liệu trong HDFS
- Scale up được (scale down khó)
- Vừa compute vừa lưu trữ

**Task Node (tuỳ chọn):**
- Chỉ chạy task (không có HDFS)
- Thêm/bớt được khi cần thêm năng lực
- Rất hợp với Spot Instance
- Tối ưu chi phí

### Framework được hỗ trợ

**Apache Spark:**
- Xử lý nhanh trong bộ nhớ
- Batch và streaming
- SQL, ML, xử lý đồ thị

**Apache Hadoop:**
- MapReduce cho xử lý batch
- HDFS để lưu trữ phân tán

**Apache HBase:**
- Database NoSQL
- Đọc/ghi thời gian thực

**Presto:**
- Engine truy vấn SQL phân tán
- Truy vấn tương tác

**Apache Flink:**
- Xử lý luồng
- Phân tích thời gian thực

**Apache Hive:**
- Data warehouse
- Truy vấn kiểu SQL

**Khác:**
- Pig, Hue, Zeppelin, Livy, Sqoop, Oozie

### Lựa chọn lưu trữ

**HDFS (Hadoop Distributed File System):**
- Phân tán trên các Core node
- Throughput cao
- Mất dữ liệu khi cluster bị terminate

**EMRFS:**
- EMR File System
- Truy cập S3 như thể là HDFS
- Dữ liệu còn lại sau khi terminate cluster
- **Khuyến nghị cho đa số trường hợp**

**Local File System:**
- Volume instance store
- Lưu trữ tạm

### Loại cluster

**Transient Cluster (tạm thời):**
- Sống ngắn (vài giờ đến vài ngày)
- Terminate sau khi xong job
- Tiết kiệm chi phí
- Dữ liệu lưu trong S3

**Long-Running Cluster (chạy dài):**
- Vài tuần, vài tháng hoặc vài năm
- Workload tương tác
- Xử lý thời gian thực
- Chi phí cao hơn

### Loại instance

**Master Node:**
- m5.xlarge (đa dụng)
- Không nặng tính toán

**Core Node:**
- r5 (tối ưu bộ nhớ) cho Spark
- m5 (đa dụng) cho workload cân bằng

**Task Node:**
- Spot Instance để tiết kiệm
- Cùng loại instance với Core node

### Lựa chọn mua

**On-Demand Instance:**
- Chi phí dự đoán được
- Không bị gián đoạn
- Dùng cho Master và Core node

**Reserved Instance:**
- Cluster chạy dài
- Giảm tới 75%
- Cam kết 1 hoặc 3 năm

**Spot Instance:**
- Giảm tới 90%
- Có thể bị ngắt
- **Best practice**: chỉ dùng cho Task node
- Spot Block: 1-6 giờ không bị ngắt

### Auto Scaling
- Thêm/bớt instance theo metric
- Scale Core hoặc Task node
- Policy tự định nghĩa
- Dựa trên metric của YARN (ContainerPending, YARNMemoryAvailablePercentage)

### Bảo mật EMR

**Mã hoá:**
- Khi lưu trữ: S3, EBS, đĩa cục bộ
- Khi truyền: TLS giữa các node

**IAM Role:**
- EMR service role
- EC2 instance profile
- Role cho Auto Scaling

**Security Group:**
- Security group cho Master, Core và Task node
- Kiểm soát lưu lượng vào/ra

**Kerberos:**
- Xác thực mạnh
- Tích hợp hệ thống doanh nghiệp

**Tích hợp Lake Formation:**
- Kiểm soát truy cập chi tiết
- Bảo mật tới mức cột

### EMR Notebooks
- Giao diện Jupyter notebook
- Phát triển tương tác
- Làm việc với cluster Spark
- Lưu trong S3

### EMR Studio
- Môi trường phát triển tích hợp (IDE)
- Xây, trực quan hoá, gỡ lỗi ứng dụng
- Không gian làm việc cộng tác

### Trường hợp dùng
1. **Xử lý và phân tích log**
2. **Phân tích clickstream**
3. **Machine learning**
4. **Xử lý dữ liệu gen**
5. **Mô hình hoá rủi ro tài chính**
6. **Pipeline ETL**

### Giá
- **Chi phí EC2 instance** (On-Demand, Reserved, Spot)
- **Phí EMR**: tính thêm theo giờ instance
- **Data transfer**: giá thông thường

### Mẹo Thi
✅ **Hadoop được quản lý**: dùng EMR cho framework big data (Spark, Hadoop)

✅ **Loại node**: Master (quản lý), Core (HDFS + compute), Task (chỉ compute)

✅ **Spot Instance**: dùng cho Task node để giảm chi phí

✅ **EMRFS**: lưu dữ liệu trong S3 để giữ được lâu

✅ **Transient cluster**: terminate sau khi xong job để tiết kiệm

---

## 4. AWS Glue

### AWS Glue là gì?
- **Dịch vụ ETL serverless**
- Phát hiện, chuẩn bị và biến đổi dữ liệu
- Data catalog để quản lý metadata
- Không phải quản lý hạ tầng

### Tính năng chính
- **Serverless**: không phải cấp server
- **Data Catalog**: kho metadata tập trung
- **Crawler**: tự động phát hiện schema
- **ETL Job**: biến đổi dữ liệu bằng Spark hoặc Python
- **Visual ETL**: giao diện kéo thả (AWS Glue Studio)

### Kiến trúc AWS Glue

```
┌────────────────────────────────────────────────────────────┐
│                      AWS Glue                              │
│                                                            │
│  ┌─────────────┐    ┌──────────────┐    ┌─────────────┐  │
│  │   Crawler   │───►│     Data     │◄───│  ETL Jobs   │  │
│  │             │    │   Catalog    │    │             │  │
│  └─────────────┘    └──────────────┘    └─────────────┘  │
│         │                   │                   │          │
└─────────┼───────────────────┼───────────────────┼──────────┘
          │                   │                   │
          ▼                   ▼                   ▼
   ┌────────────┐      ┌──────────┐       ┌──────────┐
   │  Data      │      │  Query   │       │  Output  │
   │  Sources   │      │  Tools   │       │  Data    │
   │  (S3, RDS) │      │ (Athena) │       │  (S3)    │
   └────────────┘      └──────────┘       └──────────┘
```

### Thành phần

**1. AWS Glue Data Catalog:**
- Kho metadata tập trung
- Lưu định nghĩa bảng, schema, vị trí dữ liệu
- Được Athena, EMR, Redshift Spectrum dùng chung
- Schema có phiên bản
- Tương thích Apache Hive Metastore

**2. AWS Glue Crawler:**
- Tự động phát hiện dữ liệu
- Suy ra schema
- Tạo/cập nhật bảng trong Data Catalog
- Đặt lịch chạy định kỳ được

**3. AWS Glue ETL Job:**
- Biến đổi dữ liệu bằng Spark hoặc Python
- Sinh code hoặc tự viết script
- Có phép biến đổi dựng sẵn
- Job bookmark (theo dõi dữ liệu đã xử lý)

**4. AWS Glue Studio:**
- Giao diện trực quan để tạo ETL job
- Kéo thả các phép biến đổi
- Không cần viết code

**5. AWS Glue DataBrew:**
- Công cụ chuẩn bị dữ liệu trực quan
- Làm sạch và chuẩn hoá dữ liệu
- Hơn 250 phép biến đổi dựng sẵn

### Data Catalog

**Mục đích:**
- Lưu metadata về các nguồn dữ liệu
- Định nghĩa bảng, schema, partition
- Dùng chung giữa các dịch vụ analytics của AWS

**Cấu trúc catalog:**
```
Database
  ├── Table 1
  │   ├── Schema
  │   ├── Location (S3)
  │   ├── Format (Parquet, CSV, JSON)
  │   └── Partitions
  └── Table 2
      ├── Schema
      ├── Location (S3)
      └── Format
```

**Cách nạp vào catalog:**
1. **Crawler**: tự phát hiện và lập danh mục
2. **Thủ công**: định nghĩa bảng qua Console hoặc API
3. **ETL Job**: tạo bảng từ đầu ra

### Glue Crawler

**Crawler làm gì:**
- Kết nối tới kho dữ liệu (S3, RDS, DynamoDB, JDBC)
- Xác định schema
- Tạo hoặc cập nhật bảng trong Data Catalog
- Phát hiện partition

**Cấu hình crawler:**
- **Nguồn dữ liệu**: đường dẫn S3, kết nối database
- **IAM role**: quyền truy cập dữ liệu
- **Lịch**: chạy theo yêu cầu hoặc theo lịch
- **Database đầu ra**: nơi lưu bảng

**Ví dụ:**
```
Nguồn: s3://my-bucket/sales-data/
Crawler phát hiện:
  - Định dạng: Parquet
  - Schema: sale_id, product, amount, date
  - Partition: year, month
  
Tạo bảng: sales_data trong database: analytics_db
```

### Glue ETL Job

**Loại job:**

**1. Spark Job:**
- Scala hoặc Python (PySpark)
- Xử lý phân tán
- Tập dữ liệu lớn

**2. Python Shell Job:**
- Script Python thuần
- Tập dữ liệu nhỏ
- Biến đổi đơn giản

**Thành phần của job:**
- **Nguồn dữ liệu**: từ Data Catalog hoặc trực tiếp S3
- **Biến đổi**: map, filter, join, aggregate
- **Đích**: S3, database, Data Catalog

**Script PySpark mẫu:**
```python
import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

# Initialize
args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Read from Data Catalog
datasource = glueContext.create_dynamic_frame.from_catalog(
    database = "analytics_db",
    table_name = "sales_data"
)

# Transform
filtered = Filter.apply(frame = datasource, 
                       f = lambda x: x["amount"] > 100)

# Write to S3
glueContext.write_dynamic_frame.from_options(
    frame = filtered,
    connection_type = "s3",
    connection_options = {"path": "s3://output-bucket/filtered-sales/"},
    format = "parquet"
)

job.commit()
```

**Phép biến đổi dựng sẵn:**
- **ApplyMapping**: đổi tên/bỏ trường
- **Filter**: lọc record
- **Join**: ghép tập dữ liệu
- **DropFields**: xoá cột
- **SelectFields**: giữ cột chỉ định
- **SplitFields**: tách thành nhiều frame
- **Relationalize**: làm phẳng dữ liệu lồng nhau

### Job Bookmark
- Theo dõi dữ liệu đã xử lý
- Tránh xử lý trùng
- Giữ trạng thái giữa các lần chạy
- Hữu ích cho ETL tăng dần

### Development Endpoint
- Thử và gỡ lỗi script ETL
- Phát triển tương tác
- Kết nối bằng notebook (Zeppelin, Jupyter)

### Glue DataBrew
- **Chuẩn bị dữ liệu trực quan**
- Đánh giá chất lượng dữ liệu
- Hơn 250 phép biến đổi
- Làm sạch dữ liệu không cần code

**Trường hợp dùng:**
- Xoá bản ghi trùng
- Điền giá trị thiếu
- Chuẩn hoá định dạng dữ liệu
- Lọc giá trị ngoại lai

### Glue Trigger
- **Tự động chạy job**
- Theo lịch hoặc theo sự kiện
- On-demand, theo lịch hoặc theo điều kiện
- Nối chuỗi nhiều job

**Loại trigger:**
- **Scheduled**: cron expression
- **On-demand**: kích hoạt thủ công
- **Conditional**: dựa trên việc job hoàn thành

### Ví dụ workflow
```
Crawler (S3) → Trigger → ETL Job 1 → Trigger → ETL Job 2 → Trigger → Crawler (Output)
```

### Glue và EMR

| Tính năng | AWS Glue | Amazon EMR |
|-----------|----------|------------|
| **Quản lý** | Serverless hoàn toàn | Cluster được quản lý |
| **Trường hợp dùng** | ETL, data catalog | Framework big data |
| **Mở rộng** | Tự động | Thủ công hoặc auto scaling |
| **Chi phí** | Theo DPU-giờ | Theo giờ instance |
| **Framework** | Spark, Python | Spark, Hadoop, Presto... |
| **Độ phức tạp** | Đơn giản, ít quyền kiểm soát | Kiểm soát nhiều, phức tạp |

### Trường hợp dùng
1. **ETL cho data lake**: biến đổi dữ liệu trong S3
2. **Quản lý metadata**: catalog tập trung
3. **Phát hiện schema**: tự động bằng crawler
4. **Chuẩn bị dữ liệu**: làm sạch và chuẩn hoá
5. **Tích hợp nhiều dịch vụ**: Athena, EMR, Redshift

### Giá
- **Crawler**: $0.44 mỗi DPU-giờ
- **ETL Job**: $0.44 mỗi DPU-giờ
- **Data Catalog**: miễn phí một triệu object đầu, sau đó $1 mỗi 100.000 object/tháng
- **Development Endpoint**: $0.44 mỗi DPU-giờ

### Mẹo Thi
✅ **ETL serverless**: không quản lý hạ tầng

✅ **Data Catalog**: metadata dùng chung cho Athena, EMR, Redshift Spectrum

✅ **Crawler**: tự phát hiện schema

✅ **Job Bookmark**: theo dõi dữ liệu đã xử lý, tránh trùng

✅ **Glue hay EMR**: Glue cho ETL đơn giản, EMR cho xử lý big data phức tạp

---

## 5. Amazon QuickSight

### Amazon QuickSight là gì?
- **Dịch vụ business intelligence (BI) serverless**
- Tạo dashboard và biểu đồ tương tác
- Insight nhờ machine learning
- Trả tiền theo phiên sử dụng

### Tính năng chính
- **Nhanh**: engine trong bộ nhớ SPICE
- **Serverless**: không quản lý hạ tầng
- **ML Insights**: phát hiện bất thường, dự báo
- **Embedded**: nhúng dashboard vào ứng dụng
- **Mobile**: có app iOS và Android

### Kiến trúc QuickSight

```
┌──────────────────────────────────────────────────────────┐
│                  Amazon QuickSight                       │
│                                                          │
│  ┌──────────────┐    ┌──────────┐    ┌──────────────┐  │
│  │ Data Sources │───►│  SPICE   │───►│  Dashboards  │  │
│  │              │    │  Engine  │    │              │  │
│  └──────────────┘    └──────────┘    └──────────────┘  │
│                                              │           │
└──────────────────────────────────────────────┼───────────┘
                                               │
                                               ▼
                                        ┌──────────────┐
                                        │    Users     │
                                        │  - Readers   │
                                        │  - Authors   │
                                        │  - Admins    │
                                        └──────────────┘
```

### Nguồn dữ liệu

**Nguồn AWS:**
- Amazon RDS
- Amazon Aurora
- Amazon Redshift
- Amazon Athena
- Amazon S3
- Amazon OpenSearch
- AWS IoT Analytics

**Nguồn bên thứ ba:**
- Salesforce
- Jira
- GitHub
- ServiceNow
- Adobe Analytics
- Twitter

**Upload file:**
- CSV, TSV, Excel
- JSON, XML
- ELF, CLF (định dạng log)

**Database qua JDBC:**
- MySQL, PostgreSQL
- SQL Server, Oracle
- Teradata, Presto

### SPICE (Super-fast, Parallel, In-memory Calculation Engine)

**SPICE là gì?**
- Engine dữ liệu trong bộ nhớ
- Truy vấn nhanh
- Tự sao chép để sẵn sàng cao
- Trả tiền theo dung lượng dùng

**Lợi ích:**
- **Nhanh**: phản hồi dưới một giây
- **Mở rộng**: tự scale
- **Bền vững**: dữ liệu sao chép qua nhiều AZ

**Dung lượng SPICE:**
- 10 GB mỗi user (Enterprise)
- 1 GB mỗi user (Standard)
- Mua thêm được

### Loại người dùng

**Reader:**
- Xem và tương tác với dashboard
- Không tạo được analysis hay dashboard
- Chi phí thấp hơn

**Author:**
- Tạo analysis và dashboard
- Kết nối nguồn dữ liệu
- Chia sẻ dashboard
- Chi phí cao hơn

**Admin:**
- Quản lý user và gói đăng ký
- Có mọi quyền của author

### Trực quan hoá

**Loại biểu đồ:**
- **Bar chart**: so sánh
- **Line chart**: xu hướng theo thời gian
- **Pie chart**: tỷ lệ
- **Scatter plot**: tương quan
- **Heat map**: mẫu hình trong dữ liệu
- **Pivot table**: tổng hợp dữ liệu
- **KPI**: chỉ số chính
- **Geo map**: dữ liệu theo vị trí
- **Tree map**: dữ liệu phân cấp
- **Waterfall**: tác động cộng dồn

### ML Insights

**Anomaly Detection (phát hiện bất thường):**
- Tự tìm giá trị ngoại lai
- Phát hiện mẫu bất thường
- Phân tích nguyên nhân gốc

**Forecasting (dự báo):**
- Dự đoán xu hướng tương lai
- Dựa trên dữ liệu lịch sử
- Có khoảng tin cậy

**Auto-Narratives:**
- Tóm tắt bằng ngôn ngữ tự nhiên
- Nêu insight chính bằng tiếng Anh đơn giản

**Suggested Insights:**
- Gợi ý dựa trên ML
- Phát hiện mẫu hình ẩn

### Dashboard và Analysis

**Analysis:**
- Khu làm việc để tạo biểu đồ
- Khám phá và chuẩn bị dữ liệu
- Không chia sẻ cho người khác

**Dashboard:**
- Bản chỉ đọc chụp lại từ analysis
- Chia sẻ cho người dùng
- Lọc tương tác

**Xuất bản:**
1. Tạo analysis
2. Thêm biểu đồ
3. Publish thành dashboard
4. Chia sẻ cho user hoặc group

### Chia sẻ và phân quyền

**Chia sẻ dashboard:**
- Cho từng user
- Cho group
- Gửi báo cáo qua email theo lịch

**Row-Level Security (RLS - bảo mật mức dòng):**
- Giới hạn dữ liệu theo người dùng
- Mỗi người thấy dữ liệu khác nhau
- Khai báo rule trong dataset

**Ví dụ RLS:**
```
User: john@example.com → Region: US-East
User: jane@example.com → Region: US-West

Dashboard chỉ hiện dữ liệu của Region tương ứng với từng user
```

### Embedded Analytics
- Nhúng dashboard vào ứng dụng
- BI white-label (gắn thương hiệu riêng)
- Tích hợp qua API
- Hỗ trợ SSO

### Paginated Report
- Báo cáo định dạng để in
- Bố cục chính xác từng pixel
- Gửi email theo lịch
- Xuất PDF, Excel

### QuickSight Q
- **Truy vấn bằng ngôn ngữ tự nhiên**
- Đặt câu hỏi bằng tiếng Anh đơn giản
- Dùng ML
- "What were sales last quarter?" (doanh số quý trước là bao nhiêu?)

### Giá

**Standard Edition:**
- **Author**: $12/tháng mỗi user
- **Reader**: $0.30 mỗi phiên (tối đa $5/tháng)
- **SPICE**: $0.25 mỗi GB/tháng

**Enterprise Edition:**
- **Author**: $18/tháng mỗi user
- **Reader**: $0.30 mỗi phiên (tối đa $5/tháng)
- **SPICE**: $0.38 mỗi GB/tháng
- Thêm tính năng: mã hoá, tích hợp AD, refresh hằng giờ

**Pay-per-Session:**
- Reader chỉ trả khi mở dashboard
- Tối đa $5 mỗi reader mỗi tháng
- Tiết kiệm cho người ít dùng

### Trường hợp dùng
1. **Dashboard kinh doanh**: bán hàng, marketing, vận hành
2. **Embedded analytics**: ứng dụng SaaS
3. **Phân tích ad-hoc**: BI tự phục vụ
4. **Báo cáo cho lãnh đạo**: KPI và chỉ số
5. **Khám phá dữ liệu**: biểu đồ tương tác

### Mẹo Thi
✅ **BI serverless**: không hạ tầng, trả theo phiên

✅ **Engine SPICE**: trong bộ nhớ nên nhanh

✅ **ML Insights**: phát hiện bất thường, dự báo

✅ **Nguồn dữ liệu**: kết nối RDS, Redshift, Athena, S3

✅ **Embedded**: nhúng dashboard vào ứng dụng

---

## 6. Các Dịch Vụ Analytics Khác

### Amazon OpenSearch Service (trước là Elasticsearch)
- **Engine tìm kiếm và phân tích**
- Full-text search
- Phân tích log
- Giám sát ứng dụng thời gian thực

**Trường hợp dùng:**
- Phân tích log và dữ liệu sự kiện
- Full-text search
- Phân tích clickstream
- Quản lý thông tin và sự kiện bảo mật (SIEM)

### Amazon Redshift
- Đã trình bày trong module Database
- **Data warehouse**
- Phân tích quy mô petabyte
- Lưu theo cột

### AWS Data Pipeline
- **Điều phối workflow dữ liệu**
- Chuyển dữ liệu giữa các dịch vụ AWS
- Lập lịch và giám sát pipeline
- **Lưu ý**: đang được thay bằng AWS Glue workflow

### AWS Lake Formation
- **Xây và quản lý data lake**
- Bảo mật và quản trị tập trung
- Kiểm soát truy cập chi tiết
- Có blueprint cho các kiểu nạp dữ liệu phổ biến

**Tính năng:**
- Nhập dữ liệu từ nhiều nguồn
- Kiểm soát truy cập theo tag
- Bảo mật tới mức cột
- Audit và tuân thủ

### Amazon Managed Streaming for Apache Kafka (MSK)
- **Apache Kafka được quản lý hoàn toàn**
- Xây pipeline dữ liệu streaming
- Phương án thay cho Kinesis

**MSK và Kinesis:**
- MSK: cho người đang dùng Kafka, kiểm soát nhiều hơn
- Kinesis: quản lý hoàn toàn, thuần AWS, đơn giản hơn

---

## 7. Kiến Trúc Data Lake Trên AWS

### Data Lake là gì?
- **Kho tập trung** cho mọi dữ liệu có cấu trúc và phi cấu trúc
- Lưu dữ liệu ở mọi quy mô
- Phân tích mà không phải di chuyển dữ liệu

### Data Lake trên AWS

```
┌─────────────────────────────────────────────────────────────┐
│                       Data Lake (S3)                        │
│                                                             │
│  Raw Zone      │    Processed Zone    │   Curated Zone     │
│  (Landing)     │    (Transformed)     │   (Analytics-ready)│
└─────────────────────────────────────────────────────────────┘
      │                    │                       │
      ▼                    ▼                       ▼
┌──────────┐        ┌───────────┐          ┌──────────────┐
│  Glue    │───────►│   Glue    │─────────►│   Athena     │
│ Crawler  │        │  ETL Job  │          │   EMR        │
└──────────┘        └───────────┘          │   Redshift   │
                                           │   QuickSight │
                                           └──────────────┘
```

### Best Practice

**1. Chia theo vùng (zone):**
- **Raw**: dữ liệu gốc
- **Processed**: đã làm sạch, biến đổi
- **Curated**: sẵn sàng cho nghiệp vụ, đã tổng hợp

**2. Dùng partition:**
- Tổ chức theo ngày, region...
- Truy vấn nhanh hơn
- Giảm chi phí

**3. Chọn đúng định dạng:**
- **CSV/JSON**: người đọc được, dung lượng lớn
- **Parquet/ORC**: dạng cột, nén, tốt nhất cho phân tích

**4. Lập catalog:**
- Dùng AWS Glue Data Catalog
- Metadata tập trung

**5. Bảo mật:**
- Mã hoá khi lưu trữ (S3)
- Mã hoá khi truyền (TLS)
- IAM và bucket policy
- Lake Formation để phân quyền chi tiết

---

## 8. Tổng Hợp Mẹo Thi

### Khái niệm chính

✅ **Athena**
- Truy vấn SQL serverless trên S3
- Trả theo TB quét
- Dùng Parquet/ORC và partition để tiết kiệm
- Tích hợp Glue Data Catalog

✅ **Kinesis Data Streams**
- Streaming thời gian thực, tự xử lý
- Dung lượng tính theo shard (ghi 1 MB/giây, đọc 2 MB/giây mỗi shard)
- Lưu: 24 giờ đến 365 ngày

✅ **Kinesis Firehose**
- Quản lý hoàn toàn, giao gần thời gian thực
- Không code, tự mở rộng
- Đích: S3, Redshift, OpenSearch, Splunk
- Độ trễ tối thiểu 60 giây

✅ **Kinesis Data Analytics**
- Phân tích thời gian thực bằng SQL hoặc Flink
- Xử lý dữ liệu streaming

✅ **EMR**
- Cluster Hadoop/Spark được quản lý
- Loại node: Master, Core (HDFS + compute), Task (chỉ compute)
- Dùng Spot Instance cho Task node
- Lưu dữ liệu trong S3 (EMRFS) để giữ lâu

✅ **Glue**
- ETL serverless
- Data Catalog lưu metadata
- Crawler phát hiện schema
- Job Bookmark theo dõi dữ liệu đã xử lý

✅ **QuickSight**
- BI và dashboard serverless
- Engine trong bộ nhớ SPICE
- Trả theo phiên
- ML insight (phát hiện bất thường, dự báo)

### Tình huống hay gặp

**Tình huống 1: truy vấn SQL ad-hoc trên dữ liệu S3**
- **Giải pháp**: Amazon Athena + Glue Data Catalog
- Dùng định dạng Parquet và partition

**Tình huống 2: nạp và lưu log thời gian thực**
- **Giải pháp**: Kinesis Firehose → S3
- Biến đổi bằng Lambda nếu cần

**Tình huống 3: phân tích thời gian thực trên dữ liệu streaming**
- **Giải pháp**: Kinesis Data Streams → Kinesis Data Analytics → đầu ra

**Tình huống 4: biến đổi dữ liệu quy mô lớn (Spark)**
- **Giải pháp**: AWS Glue (serverless) hoặc EMR (cluster được quản lý)
- Glue cho ETL đơn giản, EMR cho xử lý phức tạp

**Tình huống 5: dashboard business intelligence**
- **Giải pháp**: QuickSight
- Kết nối tới Athena, Redshift hoặc RDS

**Tình huống 6: xây data lake**
- **Giải pháp**: S3 + Glue + Lake Formation
- Athena để truy vấn, QuickSight để trực quan hoá

---

## 9. Bài Thực Hành

### Lab 1: Athena + Glue
1. Tạo S3 bucket và upload dữ liệu CSV
2. Chạy Glue Crawler để phát hiện schema
3. Truy vấn dữ liệu bằng Athena
4. Tạo bảng có partition
5. Tối ưu bằng định dạng Parquet

### Lab 2: Kinesis Firehose
1. Tạo Firehose delivery stream
2. Cấu hình đích là S3
3. Gửi dữ liệu bằng AWS SDK hoặc CLI
4. Thêm biến đổi bằng Lambda
5. Kiểm tra dữ liệu trong S3

### Lab 3: Glue ETL Job
1. Tạo Glue database
2. Chạy Crawler trên dữ liệu nguồn
3. Tạo ETL job trong Glue Studio
4. Thêm các phép biến đổi
5. Chạy job và kiểm tra đầu ra

### Lab 4: Dashboard QuickSight
1. Đăng ký QuickSight
2. Kết nối tới Athena hoặc S3
3. Tạo dataset
4. Dựng biểu đồ
5. Publish dashboard

---

## 10. Tài Liệu Bổ Sung

### Tài liệu AWS
- [Amazon Athena](https://docs.aws.amazon.com/athena/)
- [Amazon Kinesis](https://docs.aws.amazon.com/kinesis/)
- [Amazon EMR](https://docs.aws.amazon.com/emr/)
- [AWS Glue](https://docs.aws.amazon.com/glue/)
- [Amazon QuickSight](https://docs.aws.amazon.com/quicksight/)

### Whitepaper
- Big Data Analytics Options on AWS
- AWS Glue Best Practices
- Building Data Lakes on AWS

---

**Module tiếp theo:** [12-Architecture-Patterns →](../12-Architecture-Patterns/README.md)

**Module trước:** [← 10-Migration](../10-Migration/README.md)
