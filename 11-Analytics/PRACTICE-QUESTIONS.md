# Analytics Services - Practice Questions

> **⚠️ DISCLAIMER:** These are **original practice questions** created for educational purposes based on AWS documentation. They are **NOT actual exam questions** from the AWS certification exam.

## Exam-Standard Questions (SAA-C03)

---

### Question 1
A company stores application logs in Amazon S3 in CSV format. A data analyst needs to run ad-hoc SQL queries on this data without setting up infrastructure. Which AWS service should be used?

A. Amazon EMR  
B. Amazon Athena  
C. Amazon Redshift  
D. AWS Glue  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Athena is serverless and queries S3 data using SQL
- No infrastructure to manage
- Pay per query (per TB scanned)
- Perfect for ad-hoc querying
- EMR requires cluster management
- Redshift requires data warehouse setup
- Glue is for ETL, not querying

**References:** Amazon Athena, Serverless Analytics
</details>

---

### Question 2
A solutions architect wants to reduce the cost of Athena queries on a large dataset stored in S3. The data is currently in CSV format and queries scan the entire dataset. What should be done to optimize costs?

A. Increase the Athena query timeout  
B. Convert data to Parquet format and partition by commonly queried fields  
C. Move data to Amazon Redshift  
D. Enable S3 versioning  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Athena charges per TB scanned ($5/TB)
- Parquet is columnar format, reduces data scanned by 30-90%
- Partitioning limits data scanned to relevant partitions
- Both optimizations significantly reduce costs
- Increasing timeout doesn't reduce scanned data
- Redshift adds infrastructure costs
- S3 versioning doesn't affect query performance

**References:** Athena Performance Optimization, Columnar Formats
</details>

---

### Question 3
A real-time analytics application needs to ingest clickstream data from a website, process it with custom business logic, and store results in DynamoDB. Which AWS service should be used for data ingestion?

A. Amazon Kinesis Data Streams  
B. Amazon Kinesis Data Firehose  
C. Amazon SQS  
D. AWS DataSync  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Kinesis Data Streams is for real-time streaming with custom processing
- Supports custom consumers (Lambda, EC2, KCL)
- Real-time processing capability
- Firehose is for loading data to destinations (S3, Redshift, etc.)
- SQS is for message queuing, not streaming analytics
- DataSync is for file transfers

**References:** Kinesis Data Streams, Real-Time Processing
</details>

---

### Question 4
A company wants to load streaming IoT sensor data into Amazon S3 for analysis with minimal operational overhead. The data should be delivered every 5 minutes and compressed. Which service is MOST appropriate?

A. Amazon Kinesis Data Streams with Lambda  
B. Amazon Kinesis Data Firehose  
C. Amazon SQS with Lambda  
D. AWS IoT Core with custom application  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Kinesis Data Firehose is fully managed, no infrastructure
- Automatically loads to S3
- Built-in compression (GZIP, Snappy)
- Buffer interval supports 60-900 seconds (5 minutes = 300 seconds)
- Minimal operational overhead
- Data Streams requires consumer application
- SQS adds unnecessary complexity
- Custom application requires maintenance

**References:** Kinesis Data Firehose, Serverless Data Loading
</details>

---

### Question 5
An Athena query is scanning 10 TB of data but only needs records from the last month. The S3 bucket structure is organized by year, month, and day. How can query performance and cost be improved?

A. Use S3 Select to filter data  
B. Create a partitioned table in Athena and query specific partitions  
C. Enable S3 Intelligent-Tiering  
D. Use Athena workgroups  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Partitioning allows queries to scan only relevant data
- WHERE clause with partition keys limits scan to specific partitions
- Dramatically reduces data scanned and costs
- Example: WHERE year='2024' AND month='01'
- S3 Select reduces transfer but doesn't work with Athena
- Intelligent-Tiering is for storage costs
- Workgroups organize queries but don't optimize scans

**References:** Athena Partitioning, Query Optimization
</details>

---

### Question 6
A company needs to process streaming data in real-time using SQL queries and send alerts when certain thresholds are exceeded. Which service should be used?

A. Amazon Athena  
B. Amazon Kinesis Data Analytics  
C. Amazon Kinesis Data Firehose  
D. AWS Glue  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Kinesis Data Analytics processes streaming data with SQL
- Real-time analytics on streaming data
- Can send results to Lambda for alerts
- Athena queries static data in S3
- Firehose loads data but doesn't analyze
- Glue is for ETL jobs

**References:** Kinesis Data Analytics, Stream Processing
</details>

---

### Question 7
A data engineering team needs to run Apache Spark jobs to process large datasets. They want a managed service that handles infrastructure provisioning. Which service should they use?

A. Amazon Athena  
B. Amazon EMR  
C. AWS Glue  
D. Amazon Kinesis  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- EMR (Elastic MapReduce) is managed big data platform
- Supports Apache Spark, Hadoop, Hive, etc.
- Handles cluster provisioning and scaling
- Optimized for large-scale data processing
- Athena is for SQL queries, not Spark
- Glue supports Spark but EMR provides more control
- Kinesis is for streaming, not batch processing

**References:** Amazon EMR, Big Data Processing
</details>

---

### Question 8
A company has streaming data in Kinesis Data Streams and wants to load it into Amazon Redshift for analytics. What is the MOST operationally efficient solution?

A. Use Lambda to read from Kinesis and write to Redshift  
B. Use Kinesis Data Firehose to load data into Redshift  
C. Use EC2 instances with custom scripts  
D. Use EMR to process and load data  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Firehose can read from Data Streams and load to Redshift
- Fully managed, no code required
- Automatically scales
- Loads via S3 (COPY command)
- Lambda requires custom code and error handling
- EC2 and EMR add operational overhead

**References:** Kinesis Data Firehose, Redshift Integration
</details>

---

### Question 9
An organization uses AWS Glue Crawlers to discover schemas for data in S3. The crawler should run automatically whenever new data arrives. How can this be configured?

A. Manually run the crawler daily  
B. Use EventBridge to trigger the crawler on S3 PutObject events  
C. Use AWS Config to detect changes  
D. Crawlers cannot be triggered automatically  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- EventBridge (formerly CloudWatch Events) can trigger on S3 events
- S3 PutObject events can invoke Glue Crawler
- Automated schema discovery when new data arrives
- Manual running isn't automatic
- Config tracks configuration, doesn't trigger workflows
- Glue supports multiple trigger types

**References:** AWS Glue, EventBridge Integration
</details>

---

### Question 10
A Kinesis Data Stream has 4 shards. Producers are writing 5,000 records per second. What is the likely issue and solution?

A. Shards are over capacity; add more shards  
B. Retention period is too short; increase it  
C. No issue, this is within limits  
D. Use Kinesis Data Firehose instead  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Each shard supports 1,000 records/sec write capacity
- 4 shards = 4,000 records/sec capacity
- 5,000 records/sec exceeds capacity
- Need at least 5 shards (or use on-demand mode)
- Will receive ProvisionedThroughputExceededException
- Retention doesn't affect write capacity
- Firehose is for different use cases

**Calculation:** 4 shards × 1,000 records/sec = 4,000 records/sec < 5,000 needed

**References:** Kinesis Data Streams, Shard Capacity
</details>

---

### Question 11
A company wants to visualize data from multiple sources including S3, RDS, and Redshift. They need interactive dashboards for business users. Which AWS service should be used?

A. Amazon Athena  
B. Amazon QuickSight  
C. Amazon CloudWatch  
D. Amazon Kinesis Data Analytics  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- QuickSight is business intelligence and visualization service
- Connects to multiple data sources (S3, RDS, Redshift, etc.)
- Creates interactive dashboards
- SPICE engine for fast analytics
- Athena queries data but doesn't visualize
- CloudWatch monitors infrastructure
- Kinesis analyzes streaming data

**References:** Amazon QuickSight, Business Intelligence
</details>

---

### Question 12
A solutions architect needs to ensure data in Kinesis Data Streams is retained for 7 days for reprocessing. What should be configured?

A. Set retention period to 168 hours (7 days)  
B. Use Kinesis Data Firehose with 7-day buffer  
C. Enable extended data retention in S3  
D. Kinesis cannot retain data beyond 24 hours  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Kinesis Data Streams supports retention from 24 hours to 365 days
- Default is 24 hours
- Extended retention has additional cost
- 7 days = 168 hours
- Firehose doesn't have 7-day buffer option
- S3 is separate storage, not Kinesis retention
- Extended retention is a supported feature

**References:** Kinesis Data Streams, Data Retention
</details>

---

### Question 13
An ETL pipeline needs to transform data from multiple sources, catalog the metadata, and run the jobs on a schedule. Which AWS service provides this functionality?

A. Amazon EMR  
B. AWS Glue  
C. AWS Data Pipeline  
D. Amazon Athena  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- AWS Glue is fully managed ETL service
- Glue Data Catalog stores metadata
- Glue Crawlers discover schemas
- Glue Jobs perform transformations
- Supports scheduling
- EMR requires more management
- Data Pipeline is older service
- Athena queries, doesn't transform

**References:** AWS Glue, ETL Pipeline
</details>

---

### Question 14
A company collects application logs in CloudWatch Logs and wants to analyze them using SQL queries. What is the MOST cost-effective solution?

A. Keep logs in CloudWatch and use Logs Insights  
B. Export logs to S3 and query with Athena  
C. Stream logs to Kinesis and use Data Analytics  
D. Load logs into Redshift  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- CloudWatch Logs storage is expensive for long-term retention
- Export to S3 significantly reduces storage costs
- Athena queries S3 data with SQL ($5/TB scanned)
- Most cost-effective for infrequent analysis
- Logs Insights is good for recent logs
- Kinesis adds streaming costs
- Redshift requires cluster costs

**References:** CloudWatch Logs Export, Athena Cost Optimization
</details>

---

### Question 15
A Kinesis Data Firehose delivery stream should transform incoming JSON data using a Lambda function before storing in S3. How is this configured?

A. Firehose doesn't support transformations  
B. Enable data transformation and specify the Lambda function ARN  
C. Use Kinesis Data Analytics for transformation  
D. Transform data before sending to Firehose  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Kinesis Data Firehose supports Lambda transformation
- Configure transformation in delivery stream settings
- Firehose invokes Lambda for each batch
- Lambda can modify, filter, or enrich data
- Built-in feature, no separate service needed
- Transforming before Firehose is possible but not optimal

**References:** Kinesis Data Firehose, Data Transformation
</details>

---

### Question 16
An analytics application queries data in S3 using Athena. The queries are running slowly despite optimizations. The data is already in Parquet format and partitioned. What else can improve performance?

A. Optimize file sizes to 128 MB - 1 GB per file  
B. Switch to CSV format  
C. Disable partitioning  
D. Use smaller file sizes (1-10 MB)  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Too many small files causes performance issues
- Optimal file size is 128 MB - 1 GB
- Athena opens each file, many small files = overhead
- Combine small files into larger ones
- CSV is less efficient than Parquet
- Partitioning improves performance
- Very small files slow down queries

**References:** Athena Performance, File Size Optimization
</details>

---

### Question 17
A company uses Athena with a Glue Data Catalog. They want to ensure different teams can only query their own datasets. How should access be controlled?

A. Use S3 bucket policies  
B. Use IAM policies with Glue Catalog permissions  
C. Create separate AWS accounts  
D. Use Athena workgroups only  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- IAM policies control access to Glue Catalog databases and tables
- Fine-grained permissions per team
- Can combine with S3 bucket policies
- Separate accounts is overly complex
- Workgroups organize queries but don't enforce data access
- Glue Catalog permissions are the primary control

**References:** Athena Security, Glue Catalog Permissions
</details>

---

### Question 18
A real-time application needs guaranteed ordering of events for each user. Events should be processed in the order they arrive per user. Which Kinesis feature ensures this?

A. Use the same shard for all records  
B. Use the user ID as the partition key  
C. Enable Kinesis enhanced fan-out  
D. Use multiple shards with round-robin distribution  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Partition key determines which shard receives the record
- Same partition key always goes to the same shard
- Records in a shard are ordered by sequence number
- Using user ID ensures all user events go to same shard (ordered)
- One shard doesn't scale
- Enhanced fan-out is for parallel consumers
- Round-robin breaks ordering

**References:** Kinesis Data Streams, Ordering Guarantees
</details>

---

### Question 19
A company needs to load VPC Flow Logs into Amazon S3 for analysis with Athena. The solution should be fully managed with minimal setup. What should be configured?

A. Use Kinesis Data Streams with Lambda  
B. Use Kinesis Data Firehose as the Flow Logs destination  
C. Use CloudWatch Logs with manual export  
D. Use custom EC2 instances to collect logs  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- VPC Flow Logs can deliver directly to Kinesis Data Firehose
- Firehose automatically loads to S3
- Fully managed, no code required
- Can compress and partition data
- Manual export isn't automated
- Data Streams requires consumer application
- EC2 instances add operational overhead

**References:** VPC Flow Logs, Kinesis Data Firehose
</details>

---

### Question 20
An Athena workgroup is configured with a data usage control of 1 TB per day. A user's query would scan 1.5 TB of data. What happens?

A. The query runs and scans 1.5 TB  
B. The query is rejected  
C. The query runs but only scans 1 TB  
D. The user receives a warning but query proceeds  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Workgroup data usage controls enforce limits
- Queries exceeding the limit are rejected
- Prevents cost overruns
- User must optimize query or request limit increase
- Query doesn't partially execute
- Hard enforcement, not just a warning

**References:** Athena Workgroups, Cost Controls
</details>

---

### Question 21
A financial services company needs to securely share curated, third-party financial datasets with its data analysts on AWS. The solution must support subscription-based access and automate dataset updates. Which AWS service should be used?

A. AWS Data Exchange  
B. Amazon S3  
C. AWS Glue Data Catalog  
D. Amazon Redshift Data Sharing  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- AWS Data Exchange enables secure, subscription-based access to third-party datasets
- Automates dataset updates and notifications
- Integrates with S3, Redshift, and Lake Formation
- S3 is storage, not a data marketplace
- Glue Data Catalog is for metadata, not data sharing
- Redshift Data Sharing is for sharing data between Redshift clusters

**References:** AWS Data Exchange, Data Sharing
</details>

---

### Question 22
A healthcare company wants to build a secure data lake on AWS to store and analyze sensitive patient data. They need fine-grained access control, data cataloging, and integration with analytics services. Which service should be used to manage permissions and data cataloging?

A. AWS Lake Formation  
B. Amazon S3  
C. AWS Glue  
D. Amazon Athena  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Lake Formation provides fine-grained access control for data lakes
- Manages permissions at table, column, and row level
- Integrates with Glue Data Catalog and analytics services (Athena, Redshift, EMR)
- S3 is storage, not access management
- Glue is for ETL and cataloging, but Lake Formation extends Glue with security
- Athena is for querying, not access management

**References:** AWS Lake Formation, Data Lake Security
</details>

---

### Question 23
A media company needs to search, visualize, and analyze large volumes of log and event data in near real-time. Which AWS service is best suited for this use case?

A. Amazon OpenSearch Service  
B. Amazon Athena  
C. Amazon Redshift  
D. AWS Glue  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- OpenSearch Service (formerly Elasticsearch) is designed for log analytics, search, and visualization
- Provides near real-time indexing and querying
- Integrates with Kibana for dashboards
- Athena is for ad-hoc SQL queries, not real-time search
- Redshift is for data warehousing
- Glue is for ETL, not search/visualization

**References:** Amazon OpenSearch Service, Log Analytics
</details>

---

### Question 24
A data engineering team needs to ingest streaming data from Apache Kafka into AWS for analytics and storage. Which AWS service provides a fully managed, highly available Kafka environment?

A. Amazon MSK  
B. Amazon Kinesis Data Streams  
C. Amazon SQS  
D. AWS Glue Streaming  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Amazon MSK (Managed Streaming for Apache Kafka) provides a fully managed Kafka service
- Handles provisioning, patching, and scaling
- Integrates with Kinesis, Lambda, S3, Redshift
- Kinesis is a separate streaming service, not Kafka-compatible
- SQS is for message queuing, not streaming
- Glue Streaming is for ETL, not Kafka management

**References:** Amazon MSK, Streaming Data
</details>

---

### Question 101
A company stores large CSV files in S3 and runs SQL queries with Amazon Athena. Query cost and time must be reduced. What should be done?

A. Store the data as compressed columnar files such as Parquet and partition it  
B. Move the data to Amazon EBS  
C. Increase the Athena concurrency  
D. Convert the data to JSON  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Athena charges by data scanned, so columnar formats (Parquet, ORC), compression and partitioning reduce the amount scanned
- Option B: Athena queries data in S3, not EBS
- Option C: Concurrency does not reduce scanned data
- Option D: JSON is row-based and larger
- Ghi nhớ (VI): Giảm chi phí Athena = Parquet/ORC + nén + phân vùng.

**References:** Amazon Athena best practices
</details>

---

### Question 102
A company needs to run complex analytical SQL queries across petabytes of structured data for business intelligence. Which service should be used?

A. Amazon RDS for MySQL  
B. Amazon Redshift  
C. Amazon DynamoDB  
D. Amazon ElastiCache  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Redshift is a petabyte-scale columnar data warehouse optimized for complex analytic queries
- Option A: RDS is for transactional OLTP workloads
- Option C: DynamoDB is a key-value NoSQL database
- Option D: ElastiCache is an in-memory cache
- Ghi nhớ (VI): Data warehouse, phân tích phức tạp = Redshift.

**References:** Amazon Redshift
</details>

---

### Question 103
A business team wants interactive dashboards and visualizations built from data in S3, Athena and Redshift without managing servers. Which service should be used?

A. Amazon QuickSight  
B. AWS Glue  
C. Amazon EMR  
D. Amazon Kinesis Data Streams  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- QuickSight is a serverless business intelligence service for dashboards and visualizations
- Option B: Glue is for ETL and the data catalog
- Option C: EMR runs big data frameworks
- Option D: Data Streams ingests streaming data
- Ghi nhớ (VI): Dashboard BI = QuickSight.

**References:** Amazon QuickSight
</details>

---

### Question 104
A company wants to build a central data lake in S3 with fine-grained, centrally managed access control to databases, tables and columns. Which service should be used?

A. AWS Lake Formation  
B. AWS WAF  
C. Amazon Cognito  
D. AWS Backup  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Lake Formation simplifies building a data lake and provides centralized fine-grained permissions on top of the Glue Data Catalog
- Option B: WAF filters web traffic
- Option C: Cognito handles app user identity
- Option D: Backup manages backups
- Ghi nhớ (VI): Phân quyền chi tiết cho data lake = Lake Formation.

**References:** AWS Lake Formation
</details>

---

### Question 105
A company needs to ingest and analyze real-time streaming data with multiple consumers that can replay data from the last 7 days. Which service should be used?

A. Amazon Kinesis Data Streams  
B. Amazon SQS standard queue  
C. Amazon SNS  
D. AWS DataSync  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Kinesis Data Streams provides ordered, replayable streams with retention from 24 hours up to 365 days, and multiple consumers can read the same data
- Option B: SQS deletes messages after processing and supports no replay
- Option C: SNS pushes notifications and does not store streams
- Option D: DataSync transfers files
- Ghi nhớ (VI): Stream thời gian thực, nhiều consumer, phát lại = Kinesis Data Streams.

**References:** Amazon Kinesis Data Streams
</details>

---

### Question 201
A company stores raw data in S3 and wants to automatically discover the schema and populate a metadata catalog so Athena can query it. Which Glue component should be used?

A. AWS Glue crawler and Data Catalog  
B. AWS Glue DataBrew only  
C. Amazon Redshift snapshot  
D. AWS Batch  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- A Glue crawler scans data sources, infers schemas and creates tables in the Glue Data Catalog that Athena, EMR and Redshift Spectrum can use
- Option B: DataBrew is a visual data preparation tool
- Option C: Snapshots are backups
- Option D: Batch runs batch jobs
- Ghi nhớ (VI): Tự khám phá schema, tạo catalog = Glue crawler + Data Catalog.

**References:** AWS Glue
</details>

---

### Question 202
A company needs to process streaming data in real time to compute rolling metrics using SQL or Apache Flink. Which service should be used?

A. Amazon QuickSight  
B. AWS Glue crawler  
C. Amazon Athena  
D. Amazon Managed Service for Apache Flink (formerly Kinesis Data Analytics)  

<details>
<summary>Show Answer</summary>

**Answer: D**

**Explanation:**
- Managed Service for Apache Flink analyzes streaming data in real time with SQL or Flink applications
- Option A: QuickSight is a BI tool
- Option B: A crawler discovers schemas
- Option C: Athena queries data at rest in S3
- Ghi nhớ (VI): Xử lý stream thời gian thực bằng SQL/Flink = Managed Flink (trước là Kinesis Data Analytics).

**References:** Amazon Managed Service for Apache Flink
</details>

---

### Question 203
A company needs to search and analyze large volumes of application logs with full-text search and visualize them in dashboards. Which service should be used?

A. AWS Glue  
B. Amazon RDS  
C. Amazon SQS  
D. Amazon OpenSearch Service  

<details>
<summary>Show Answer</summary>

**Answer: D**

**Explanation:**
- OpenSearch Service supports log analytics, full-text search and dashboards (OpenSearch Dashboards)
- Option A: Glue is an ETL service
- Option B: RDS is a relational database
- Option C: SQS is a queue
- Ghi nhớ (VI): Tìm kiếm full-text và phân tích log = OpenSearch.

**References:** Amazon OpenSearch Service
</details>

---

### Question 204
A company wants to run Apache Spark and Hadoop jobs for large-scale data processing on a managed cluster. Which service should be used?

A. Amazon Athena  
B. AWS Lambda  
C. Amazon Neptune  
D. Amazon EMR  

<details>
<summary>Show Answer</summary>

**Answer: D**

**Explanation:**
- Amazon EMR is a managed big data platform for Spark, Hadoop, Hive and other frameworks
- Option A: Athena runs interactive SQL queries and not Spark clusters
- Option B: Lambda has execution time limits
- Option C: Neptune is a graph database
- Ghi nhớ (VI): Spark/Hadoop = EMR.

**References:** Amazon EMR
</details>

---

### Question 205
A company has a Redshift data warehouse and wants to query exabytes of data in S3 without loading it into Redshift. What should be used?

A. AWS Snowball  
B. AWS Direct Connect  
C. Amazon Redshift Spectrum  
D. Amazon ElastiCache  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- Redshift Spectrum lets Redshift run SQL queries directly against data in S3
- Option A: Snowball transfers data
- Option B: Direct Connect is a network link
- Option D: ElastiCache is a cache
- Ghi nhớ (VI): Query S3 từ Redshift không cần nạp dữ liệu = Redshift Spectrum.

**References:** Amazon Redshift Spectrum
</details>

---

### Question 206
A company runs Apache Kafka on-premises and wants a fully managed service on AWS that keeps the existing Kafka APIs and applications working without code changes. Which service should be used?

A. Amazon Managed Streaming for Apache Kafka (MSK)  
B. Amazon SQS  
C. Amazon SNS  
D. Amazon Kinesis Data Streams  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Amazon MSK runs Apache Kafka as a managed service, compatible with existing Kafka clients and tools
- Option B: SQS is a message queue
- Option C: SNS is a pub/sub notification service
- Option D: Kinesis uses its own APIs and would require changes
- Ghi nhớ (VI): Kafka có sẵn muốn chuyển lên AWS không sửa code = MSK.

**References:** Amazon MSK
</details>

---

## Summary

### Key Concepts Tested:
1. **Amazon Athena**: Serverless SQL queries on S3, performance optimization, partitioning
2. **Kinesis Data Streams**: Real-time streaming, shard capacity, ordering, retention
3. **Kinesis Data Firehose**: Managed data loading, transformations, destinations
4. **Kinesis Data Analytics**: Real-time SQL analytics on streams
5. **Amazon EMR**: Managed big data processing, Spark/Hadoop
6. **AWS Glue**: ETL, Data Catalog, Crawlers
7. **Amazon QuickSight**: Business intelligence and visualization
8. **AWS Data Exchange**: Secure data sharing, subscription-based access
9. **AWS Lake Formation**: Data lake security, access control, data cataloging
10. **Amazon OpenSearch Service**: Log analytics, search, and visualization
11. **Amazon MSK**: Managed Apache Kafka service

### Exam Tips:
- ✅ Athena charges $5 per TB scanned - optimize with Parquet and partitions
- ✅ Each Kinesis shard: 1 MB/s or 1,000 records/s write, 2 MB/s read
- ✅ Use Firehose for simple loading to S3/Redshift/OpenSearch
- ✅ Use Data Streams for custom processing with ordering guarantees
- ✅ Partition key determines shard (same key = same shard = ordering)
- ✅ Glue Crawlers automatically discover schemas
- ✅ EMR for Apache Spark/Hadoop workloads
- ✅ QuickSight for dashboards and BI
- ✅ Parquet/ORC formats reduce costs 30-90% vs CSV/JSON

