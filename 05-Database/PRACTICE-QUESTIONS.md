# Database Services - Practice Questions

> **⚠️ DISCLAIMER:** These are **original practice questions** created for educational purposes based on AWS documentation. They are **NOT actual exam questions** from the AWS certification exam.

## Exam-Standard Questions (SAA-C03)

---

### Question 1
A company needs a relational database with automatic scaling, high availability across multiple AZs, and automatic failover. They want minimal database administration. Which service should be used?

A. Amazon RDS MySQL  
B. Amazon Aurora  
C. Amazon DynamoDB  
D. Amazon Redshift  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- **Amazon Aurora** provides:
  - MySQL/PostgreSQL compatibility
  - 5x performance of MySQL, 3x of PostgreSQL
  - Automatic scaling (storage up to 128 TB)
  - Multi-AZ by design (6 copies across 3 AZs)
  - Automatic failover (< 30 seconds)
  - Serverless option available

**Aurora vs RDS**:
- **Aurora**: Better performance, auto-scaling storage, faster replication
- **RDS**: Standard MySQL/PostgreSQL, simpler

**Aurora Features**:
- Up to 15 read replicas
- Continuous backup to S3
- Point-in-time recovery
- Backtrack (rewind database)

**References:** Amazon Aurora, RDS vs Aurora
</details>

---

### Question 2
An application requires sub-millisecond latency for read/write operations with automatic scaling to handle millions of requests per second. Which database should be used?

A. Amazon RDS  
B. Amazon DynamoDB  
C. Amazon Aurora  
D. Amazon DocumentDB  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- **Amazon DynamoDB** is fully managed NoSQL database
  - Single-digit millisecond latency
  - Scales to 10+ trillion requests/day
  - Automatic scaling
  - Multi-AZ replication built-in
  - Serverless option (on-demand pricing)

**DynamoDB Features**:
- Key-value and document database
- DynamoDB Streams (change data capture)
- Global Tables (multi-region replication)
- DynamoDB Accelerator (DAX) for microsecond latency
- Point-in-time recovery
- On-demand and provisioned capacity modes

**When to use DynamoDB**:
- Need extreme scale
- Variable workloads
- Need sub-10ms latency
- Key-value or document data model

**References:** Amazon DynamoDB, NoSQL Databases
</details>

---

### Question 3
A company wants to cache database query results to reduce read load on their RDS database and improve response times. Which service should be used?

A. Amazon CloudFront  
B. Amazon ElastiCache  
C. DynamoDB Accelerator (DAX)  
D. Amazon S3  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- **Amazon ElastiCache** provides in-memory caching
  - Redis or Memcached engines
  - Microsecond latency
  - Reduces database load
  - Session storage
  - Leaderboards, real-time analytics

**ElastiCache Engines**:

| Feature | Redis | Memcached |
|---------|-------|-----------|
| **Data Types** | Advanced (strings, sets, sorted sets) | Simple (strings) |
| **Persistence** | Yes (snapshots) | No |
| **Replication** | Yes (Multi-AZ) | No |
| **Pub/Sub** | Yes | No |
| **Sorted Sets** | Yes (leaderboards) | No |
| **Multi-threaded** | No | Yes |

**Common Pattern**: Application → ElastiCache → RDS (cache-aside)

**References:** Amazon ElastiCache, Caching Strategies
</details>

---

### Question 4
A data warehouse requires complex analytical queries across petabytes of data. Which AWS database service is MOST appropriate?

A. Amazon RDS  
B. Amazon DynamoDB  
C. Amazon Redshift  
D. Amazon Aurora  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- **Amazon Redshift** is data warehouse service
  - Columnar storage
  - Massively parallel processing (MPP)
  - Petabyte-scale
  - SQL queries (PostgreSQL-compatible)
  - Integration with S3, EMR, Glue

**Redshift Features**:
- Columnar storage (better compression, faster queries)
- Redshift Spectrum (query S3 data directly)
- Automatic backups and snapshots
- Encryption at rest and in transit
- Concurrency Scaling (handle burst queries)
- Result caching

**Redshift vs RDS**:
- **Redshift**: Analytics, OLAP, data warehouse
- **RDS**: Transactional, OLTP, operational database

**Use Cases**:
- Business intelligence
- Historical data analysis
- Large-scale analytics
- Reporting

**References:** Amazon Redshift, Data Warehousing
</details>

---

### Question 5
A MongoDB application needs to be migrated to AWS with minimal changes. Which service should be used?

A. Amazon RDS  
B. Amazon DynamoDB  
C. Amazon DocumentDB  
D. Amazon Neptune  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- **Amazon DocumentDB** is MongoDB-compatible document database
  - Fully managed
  - MongoDB 3.6 and 4.0 compatibility
  - Scales to millions of requests/second
  - Multi-AZ replication
  - Automatic backups

**DocumentDB Features**:
- Document data model (JSON)
- MongoDB drivers and tools compatible
- Storage auto-scales to 64 TB
- Up to 15 read replicas
- Continuous backup to S3

**Migration**: Use AWS Database Migration Service (DMS)

**When to use**:
- Existing MongoDB workloads
- Document-oriented data
- Need managed service

**References:** Amazon DocumentDB, MongoDB on AWS
</details>

---

### Question 6
An application needs to store relationships between data entities (social network connections, fraud detection). Which database is MOST suitable?

A. Amazon RDS  
B. Amazon DynamoDB  
C. Amazon Neptune  
D. Amazon DocumentDB  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- **Amazon Neptune** is graph database
  - Store and query highly connected data
  - Supports Gremlin and SPARQL
  - Fast relationship queries
  - Multi-AZ replication

**Neptune Use Cases**:
- Social networks
- Fraud detection
- Recommendation engines
- Knowledge graphs
- Network topology
- Supply chain

**Graph vs Relational**:
- **Graph**: Complex relationships, traversals
- **Relational**: Joins become expensive for deep relationships
- Graph databases optimize for relationship queries

**References:** Amazon Neptune, Graph Databases
</details>

---

### Question 7
A company needs to run an RDS database with automatic failover to a standby instance in another AZ. What should be configured?

A. RDS Read Replicas  
B. RDS Multi-AZ Deployment  
C. RDS Snapshots  
D. RDS Cross-Region Replication  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- **RDS Multi-AZ** provides high availability
  - Synchronous replication to standby
  - Automatic failover (1-2 minutes)
  - Same region, different AZ
  - No manual intervention

**Multi-AZ vs Read Replicas**:

| Feature | Multi-AZ | Read Replicas |
|---------|----------|---------------|
| **Purpose** | High availability | Read scaling |
| **Replication** | Synchronous | Asynchronous |
| **Failover** | Automatic | Manual promotion |
| **Access** | Standby not accessible | Can read from replicas |
| **Region** | Same | Same or cross-region |

**Multi-AZ Failover Triggers**:
- AZ failure
- Instance failure
- Storage failure
- Software patching (planned)

**References:** RDS Multi-AZ, High Availability
</details>

---

### Question 8
An application requires DynamoDB but needs to support complex queries with multiple attributes. What feature should be used?

A. DynamoDB Streams  
B. DynamoDB Global Secondary Index (GSI)  
C. DynamoDB Auto Scaling  
D. DynamoDB Accelerator (DAX)  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- **Global Secondary Index (GSI)**:
  - Query on non-primary key attributes
  - Different partition and sort keys than base table
  - Eventually consistent reads
  - Can be added after table creation

**DynamoDB Index Types**:

| Type | Keys | Projection | Creation |
|------|------|------------|----------|
| **LSI** | Same partition key | Can choose | At table creation only |
| **GSI** | Different keys | Can choose | Anytime |

**GSI Use Cases**:
- Query by different attributes
- Support multiple access patterns
- Flexible querying

**Example**:
- Table: Partition Key = UserID
- GSI: Partition Key = Email
- Can now query by email

**References:** DynamoDB Indexes, GSI vs LSI
</details>

---

### Question 9
A company wants to achieve microsecond latency for DynamoDB read operations. Which feature should be enabled?

A. DynamoDB Streams  
B. DynamoDB Global Tables  
C. DynamoDB Accelerator (DAX)  
D. DynamoDB Auto Scaling  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- **DynamoDB Accelerator (DAX)**:
  - In-memory cache for DynamoDB
  - Microsecond latency (vs millisecond)
  - Fully managed, highly available
  - No application code changes (drop-in replacement)

**DAX Benefits**:
- 10x performance improvement for read-heavy workloads
- Reduces read load on DynamoDB
- Eventually consistent reads
- Write-through cache

**DAX vs ElastiCache**:
- **DAX**: DynamoDB-specific, easier integration
- **ElastiCache**: General purpose, more control

**When to use DAX**:
- Read-heavy workloads
- Need microsecond latency
- Repeated reads of same items
- Real-time bidding, gaming

**References:** DynamoDB Accelerator (DAX), Caching
</details>

---

### Question 10
An RDS database needs to handle increased read traffic. Write traffic is low. What is the MOST cost-effective solution?

A. Upgrade to larger instance  
B. Enable RDS Multi-AZ  
C. Create RDS Read Replicas  
D. Use ElastiCache  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- **RDS Read Replicas**:
  - Asynchronous replication
  - Offload read traffic from primary
  - Up to 15 replicas (Aurora)
  - Same region or cross-region
  - Can be promoted to standalone

**Read Replica Use Cases**:
- Read-heavy workloads
- Reporting/analytics (separate from production)
- Cross-region disaster recovery (promotion)
- Read scaling

**Benefits**:
- Cost-effective scaling for reads
- No impact on primary instance
- Can use different instance types

**Replication Lag**: Monitor with CloudWatch metric

**References:** RDS Read Replicas, Read Scaling
</details>

---

### Question 11
A global application requires DynamoDB tables to be replicated across multiple AWS regions with low-latency local reads and writes. Which feature should be used?

A. DynamoDB Streams  
B. DynamoDB Global Tables  
C. DynamoDB Cross-Region Replication  
D. AWS Database Migration Service  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- **DynamoDB Global Tables**:
  - Multi-region, multi-active replication
  - Bi-directional replication
  - Local read/write in each region
  - Sub-second latency
  - Conflict resolution (last writer wins)

**Global Tables Requirements**:
- DynamoDB Streams enabled
- Same table name across regions
- Same primary key structure

**Use Cases**:
- Global applications
- Disaster recovery
- Multi-region high availability
- Reduce latency for global users

**References:** DynamoDB Global Tables, Multi-Region
</details>

---

### Question 12
A company needs to ensure RDS database backups are retained for 90 days for compliance. What should be configured?

A. Automated Backups with 90-day retention  
B. Manual Snapshots  
C. Both automated backups (35 days) and manual snapshots  
D. RDS Cross-Region Replication  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- **RDS Automated Backups**: Max 35 days retention
- **Manual Snapshots**: Retained until explicitly deleted
- For > 35 days: Use manual snapshots

**RDS Backup Types**:

| Type | Retention | Deleted with DB | Use Case |
|------|-----------|-----------------|----------|
| **Automated** | 1-35 days | Yes | Point-in-time recovery |
| **Manual** | Until deleted | No | Long-term retention |

**Best Practice for Long Retention**:
1. Enable automated backups (35 days)
2. Create manual snapshots for long-term
3. Use lifecycle policies to copy to S3/Glacier

**Automated Backup Features**:
- Daily full snapshot
- Transaction logs every 5 minutes
- Point-in-time recovery within retention period

**References:** RDS Backups, Backup Retention
</details>

---

### Question 13
An application needs time-series data storage for IoT sensor data with automatic data retention policies. Which database is MOST appropriate?

A. Amazon DynamoDB  
B. Amazon RDS  
C. Amazon Timestream  
D. Amazon Redshift  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- **Amazon Timestream** is purpose-built for time-series data
  - IoT, DevOps, analytics
  - Automatic data lifecycle management
  - Built-in time-series analytics
  - 1000x faster, 1/10th cost vs relational

**Timestream Features**:
- Automatic tiering (memory → magnetic)
- Built-in time-series functions
- Serverless, auto-scaling
- SQL queries

**Use Cases**:
- IoT sensor data
- Application monitoring
- DevOps metrics
- Industrial telemetry

**Timestream vs Alternatives**:
- **DynamoDB**: General NoSQL, manual TTL
- **Redshift**: Data warehouse, not optimized for time-series
- **Timestream**: Purpose-built, best for time-series

**References:** Amazon Timestream, Time-Series Databases
</details>

---

### Question 14
A company wants to migrate an on-premises Oracle database to AWS with minimal downtime. Which service should be used?

A. AWS Database Migration Service (DMS)  
B. AWS DataSync  
C. AWS Snowball  
D. Manual export/import  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- **AWS DMS** (Database Migration Service):
  - Migrate databases with minimal downtime
  - Source database remains operational
  - Supports homogeneous and heterogeneous migrations
  - Continuous data replication

**DMS Migration Types**:
1. **Homogeneous**: Oracle → Oracle, MySQL → Aurora MySQL
2. **Heterogeneous**: Oracle → Aurora PostgreSQL (use SCT)

**DMS Features**:
- Continuous replication
- Multi-AZ for high availability
- Automatic failover
- Supports many database engines

**Migration Steps**:
1. Create replication instance
2. Configure source and target endpoints
3. Create migration task
4. Full load + CDC (Change Data Capture)
5. Cutover when ready

**References:** AWS Database Migration Service, Database Migration
</details>

---

### Question 15
An application uses RDS MySQL. The company wants to encrypt an existing unencrypted database. What is the correct approach?

A. Enable encryption on the existing database  
B. Create encrypted snapshot, restore to new encrypted instance  
C. Use AWS KMS to encrypt in-place  
D. Export data and re-import to encrypted instance  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- **Cannot encrypt existing RDS instance directly**
- Must create encrypted copy

**Encryption Process**:
1. Create snapshot of unencrypted DB
2. Copy snapshot with encryption enabled
3. Restore encrypted snapshot to new DB instance
4. Update application endpoint
5. Delete old instance

**RDS Encryption**:
- Uses AWS KMS for key management
- Encrypts data at rest (storage, backups, snapshots, read replicas)
- Cannot disable encryption once enabled
- Minimal performance impact

**Alternative**: Use AWS DMS to migrate with encryption enabled

**References:** RDS Encryption, Encrypting Existing Databases
</details>

---

### Question 16
A DynamoDB table experiences variable traffic patterns throughout the day. What capacity mode should be used to optimize costs?

A. Provisioned Capacity  
B. On-Demand Capacity  
C. Reserved Capacity  
D. Auto Scaling  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- **On-Demand Capacity**:
  - Pay per request
  - No capacity planning
  - Scales automatically
  - Ideal for unpredictable/variable workloads

**Capacity Modes Comparison**:

| Mode | Best For | Pricing | Scaling |
|------|----------|---------|---------|
| **On-Demand** | Variable traffic | Per request | Automatic |
| **Provisioned** | Predictable traffic | Per hour (RCU/WCU) | Manual or Auto Scaling |

**When to Use**:
- **On-Demand**: New tables, unpredictable, spiky traffic
- **Provisioned**: Predictable, steady traffic, cost optimization

**Cost**: On-Demand can be more expensive for consistent workloads

**Can switch between modes** once per 24 hours

**References:** DynamoDB Capacity Modes, On-Demand vs Provisioned
</details>

---

### Question 17
An application requires ACID transactions across multiple DynamoDB tables. Which feature should be used?

A. DynamoDB Streams  
B. DynamoDB Transactions  
C. DynamoDB Batch Operations  
D. DynamoDB Global Tables  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- **DynamoDB Transactions**:
  - ACID properties (Atomicity, Consistency, Isolation, Durability)
  - All-or-nothing operations
  - Up to 100 items or 4 MB per transaction
  - TransactWriteItems and TransactGetItems

**Transaction Use Cases**:
- Financial transactions
- Order processing
- Inventory management
- Need data consistency across items

**Transaction APIs**:
- `TransactWriteItems`: Atomic writes
- `TransactGetItems`: Snapshot reads

**Cost**: 2x the cost of standard reads/writes

**References:** DynamoDB Transactions, ACID Compliance
</details>

---

### Question 18
A company wants to track changes to DynamoDB items in real-time to update materialized views and trigger workflows. Which feature should be used?

A. DynamoDB Auto Scaling  
B. DynamoDB Streams  
C. DynamoDB Backups  
D. CloudWatch Events  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- **DynamoDB Streams**:
  - Ordered record of item-level changes
  - Near real-time (typically < 1 second)
  - 24-hour retention
  - Exactly-once delivery

**Stream View Types**:
- **KEYS_ONLY**: Only key attributes
- **NEW_IMAGE**: Entire item after change
- **OLD_IMAGE**: Entire item before change
- **NEW_AND_OLD_IMAGES**: Both before and after

**Use Cases**:
- Update materialized views
- Trigger Lambda functions
- Cross-region replication (Global Tables)
- Data pipelines
- Analytics

**Common Pattern**: DynamoDB Streams → Lambda → Process changes

**References:** DynamoDB Streams, Change Data Capture
</details>

---

### Question 19
An Aurora database cluster needs to handle analytics queries without impacting production traffic. What should be configured?

A. Aurora Read Replicas  
B. Aurora Serverless  
C. Aurora Global Database  
D. RDS Read Replicas  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- **Aurora Read Replicas**:
  - Up to 15 replicas
  - Low replication lag (< 10ms)
  - Offload read traffic
  - Can have custom endpoints

**Aurora Custom Endpoints**:
- Direct specific workloads to specific replicas
- Example: Analytics queries to larger instances

**Reader Endpoint**:
- Load balances across all read replicas
- Automatic failover if primary fails

**Aurora Auto Scaling**:
- Automatically add/remove replicas based on load

**References:** Aurora Read Replicas, Aurora Endpoints
</details>

---

### Question 20
A serverless application needs a database that automatically scales capacity based on workload. Which option is MOST suitable?

A. RDS with Auto Scaling  
B. Aurora Serverless  
C. DynamoDB On-Demand  
D. Both B and C  

<details>
<summary>Show Answer</summary>

**Answer: D**

**Explanation:**
Both are suitable for serverless applications:

**Aurora Serverless**:
- Automatically scales compute capacity
- Pay per second for compute
- Ideal for intermittent/unpredictable workloads
- SQL database (PostgreSQL/MySQL)

**DynamoDB On-Demand**:
- Automatically scales throughput
- Pay per request
- NoSQL database
- Sub-10ms latency

**Choose Based On**:
- **Need SQL, relational** → Aurora Serverless
- **Need NoSQL, extreme scale** → DynamoDB On-Demand
- **Intermittent workloads** → Both work
- **Dev/test environments** → Aurora Serverless
- **Serverless apps** → Both work

**References:** Aurora Serverless, DynamoDB On-Demand, Serverless Databases
</details>

---

### Question 21
A development team needs a fully managed, scalable, and highly available Apache Cassandra-compatible database for their application. Which AWS service should they use?

A. Amazon Keyspaces  
B. Amazon DynamoDB  
C. Amazon RDS for PostgreSQL  
D. Amazon Aurora  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Amazon Keyspaces is a managed Cassandra-compatible database
- Supports Cassandra Query Language (CQL)
- DynamoDB is NoSQL but not Cassandra-compatible
- RDS and Aurora are relational databases

**References:** Amazon Keyspaces, Managed Cassandra
</details>

---

### Question 22
A financial institution needs a fully managed, immutable, cryptographically verifiable ledger database for recording transactions. Which AWS service should they use?

A. Amazon QLDB  
B. Amazon Aurora  
C. Amazon RDS  
D. Amazon DynamoDB  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Amazon QLDB (Quantum Ledger Database) is a fully managed ledger database
- Provides immutable, cryptographically verifiable transaction log
- Aurora, RDS, and DynamoDB are not ledger databases

**References:** Amazon QLDB, Ledger Database
</details>

---

### Question 101
A company runs a production Amazon RDS for MySQL database and needs automatic failover to a standby in another Availability Zone with no data loss. What should be configured?

A. A Read Replica in the same AZ  
B. A Multi-AZ deployment  
C. Daily manual snapshots  
D. An Amazon ElastiCache cluster  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Multi-AZ keeps a synchronously replicated standby in another AZ and fails over automatically
- Option A: Read Replicas use asynchronous replication and are for scaling reads
- Option C: Snapshots allow recovery but not automatic failover
- Option D: ElastiCache is a caching layer
- Ghi nhớ (VI): Multi-AZ = chịu lỗi (HA); Read Replica = tăng đọc.

**References:** Amazon RDS Multi-AZ
</details>

---

### Question 102
Reporting queries on an RDS database are slowing down the production application. How can the load be offloaded with the LEAST change?

A. Enable Multi-AZ and send reports to the standby  
B. Create a Read Replica and point the reporting queries to it  
C. Increase the retention of automated backups  
D. Move the data to Amazon S3 Glacier  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Read Replicas serve read traffic using asynchronous replication, and can also be created in another Region
- Option A: The Multi-AZ standby cannot be used for reads in a standard RDS Multi-AZ instance deployment
- Option C: Backups do not offload queries
- Option D: Glacier is archival and cannot run queries directly
- Ghi nhớ (VI): Tách truy vấn báo cáo ra khỏi DB chính = Read Replica.

**References:** Amazon RDS Read Replicas
</details>

---

### Question 103
A company needs a disaster recovery database in another Region with an RPO of about one second, a recovery time under a minute, and low-latency local reads in that Region. Which solution fits BEST?

A. Copy RDS snapshots to another Region every hour  
B. An RDS Read Replica in another Region that is promoted manually  
C. Amazon Aurora Global Database  
D. AWS DMS with ongoing replication to a self-managed database  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- Aurora Global Database replicates across Regions with typical lag under a second using dedicated infrastructure and can fail over in under a minute
- The secondary Region serves local low-latency reads
- Option A: Hourly snapshot copy gives an RPO of up to an hour
- Option B: Manual promotion is slower and replication is less performant
- Option D: A self-managed target adds operational overhead
- Ghi nhớ (VI): DR đa Region, RPO ~1 giây = Aurora Global Database.

**References:** Amazon Aurora Global Database
</details>

---

### Question 104
Many AWS Lambda functions open connections to an RDS database and during traffic spikes the database runs out of connections. What should a solutions architect recommend?

A. Increase the Lambda memory  
B. Use Amazon RDS Proxy  
C. Switch to a larger Availability Zone  
D. Enable S3 Transfer Acceleration  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- RDS Proxy pools and shares database connections, reducing connection storms from Lambda and improving failover time
- Option A: Memory does not change the number of database connections
- Option C: Availability Zones are not sized
- Option D: Transfer Acceleration is an S3 feature
- Ghi nhớ (VI): Lambda làm cạn kết nối DB = RDS Proxy.

**References:** Amazon RDS Proxy
</details>

---

### Question 105
A new application has unpredictable, spiky traffic and the team does not want to plan capacity for its Amazon DynamoDB table. Which capacity mode should be used?

A. Provisioned capacity with Auto Scaling disabled  
B. On-demand capacity  
C. Reserved capacity  
D. Global Tables  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- On-demand mode scales automatically to serve requests and you pay per request, which suits unpredictable workloads
- Option A: Fixed provisioned capacity can throttle during spikes
- Option C: Reserved capacity is a discount for steady, predictable usage
- Option D: Global Tables provide multi-Region replication, not capacity planning
- Ghi nhớ (VI): Lưu lượng khó đoán = DynamoDB on-demand.

**References:** Amazon DynamoDB capacity modes
</details>

---

### Question 106
A read-heavy DynamoDB application needs response times in microseconds without changing its application logic significantly. What should be added?

A. Amazon DynamoDB Accelerator (DAX)  
B. DynamoDB Streams  
C. Amazon Aurora read replicas  
D. AWS Global Accelerator  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- DAX is a fully managed in-memory cache for DynamoDB that reduces read latency from milliseconds to microseconds and is API-compatible
- Option B: Streams capture item changes for processing
- Option C: Aurora replicas are unrelated to DynamoDB
- Option D: Global Accelerator improves network path performance to endpoints
- Ghi nhớ (VI): Đọc DynamoDB nhanh cỡ micro giây = DAX.

**References:** Amazon DynamoDB Accelerator
</details>

---

### Question 107
A company must encrypt an existing unencrypted Amazon RDS database. What is the correct approach?

A. Modify the DB instance and enable encryption in place  
B. Take a snapshot, copy the snapshot with encryption enabled, and restore a new DB instance from the encrypted copy  
C. Enable S3 default encryption  
D. Create a Read Replica and encrypt it later  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Encryption at rest cannot be turned on for an existing unencrypted instance
- The standard method is snapshot, encrypted copy, then restore
- Option A: In-place encryption is not supported
- Option C: S3 settings do not affect RDS
- Option D: A replica of an unencrypted instance cannot be encrypted separately
- Ghi nhớ (VI): DB chưa mã hóa muốn mã hóa = snapshot, copy có mã hóa, restore.

**References:** Encrypting Amazon RDS resources
</details>

---

### Question 201
An application has a highly variable and unpredictable relational database workload and the team wants capacity to scale automatically in fine-grained increments. Which service fits BEST?

A. Amazon RDS with a fixed instance size  
B. Amazon EC2 with a self-managed MySQL  
C. Amazon Aurora Serverless v2  
D. Amazon Redshift  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- Aurora Serverless v2 scales capacity up and down automatically in small increments to match demand
- Option A: A fixed size does not adapt to variable load
- Option B: Self-managed databases need manual capacity and administration
- Option D: Redshift is a data warehouse
- Ghi nhớ (VI): CSDL quan hệ, tải biến động = Aurora Serverless.

**References:** Amazon Aurora Serverless
</details>

---

### Question 202
A DynamoDB table stores session items that should be deleted automatically after 24 hours at no extra cost. What should be used?

A. A scheduled Lambda that scans the table  
B. DynamoDB Time to Live (TTL)  
C. DynamoDB Streams  
D. DAX  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- TTL deletes expired items automatically in the background at no additional charge
- Option A: A scan-and-delete function consumes read and write capacity and costs more
- Option C: Streams capture changes but do not delete items
- Option D: DAX is a cache
- Ghi nhớ (VI): Tự xóa item hết hạn miễn phí = DynamoDB TTL.

**References:** DynamoDB Time to Live
</details>

---

### Question 203
A company wants an AWS Lambda function to run every time an item in a DynamoDB table is inserted or modified. What should be configured?

A. An RDS read replica  
B. A CloudFront distribution  
C. DynamoDB Streams with a Lambda trigger  
D. DynamoDB Accelerator  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- DynamoDB Streams records item-level changes in order, and Lambda can be invoked as a stream consumer
- Option A: Read replicas belong to RDS
- Option B: CloudFront is a CDN
- Option D: DAX is a cache and does not trigger code
- Ghi nhớ (VI): Phản ứng khi item thay đổi = DynamoDB Streams + Lambda.

**References:** DynamoDB Streams
</details>

---

### Question 204
A social networking application needs a database optimized for storing and querying highly connected relationships (friends of friends) with millisecond latency. Which service should be used?

A. Amazon RDS for MySQL  
B. Amazon Neptune  
C. Amazon DynamoDB  
D. Amazon Redshift  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Amazon Neptune is a fully managed graph database designed for highly connected datasets
- Option A: Relational joins across many relationship levels are slow
- Option C: DynamoDB is a key-value store, not optimized for graph traversals
- Option D: Redshift is a data warehouse
- Ghi nhớ (VI): Dữ liệu quan hệ dạng đồ thị = Neptune.

**References:** Amazon Neptune
</details>

---

### Question 205
A company wants to migrate its MongoDB workload to AWS with minimal application changes using a fully managed database. Which service should it use?

A. Amazon Aurora PostgreSQL  
B. Amazon Redshift  
C. Amazon Timestream  
D. Amazon DocumentDB (with MongoDB compatibility)  

<details>
<summary>Show Answer</summary>

**Answer: D**

**Explanation:**
- DocumentDB is a managed document database that is compatible with MongoDB APIs
- Option A: Aurora PostgreSQL is relational
- Option B: Redshift is a data warehouse
- Option C: Timestream is for time-series data
- Ghi nhớ (VI): Chuyển MongoDB sang AWS = DocumentDB.

**References:** Amazon DocumentDB
</details>

---

### Question 206
An administrator accidentally deleted rows in an RDS database 10 minutes ago and wants to restore the data to the state just before the deletion. What should be used?

A. A Multi-AZ failover  
B. A manual snapshot taken last month  
C. A read replica promotion  
D. Point-in-time restore from automated backups  

<details>
<summary>Show Answer</summary>

**Answer: D**

**Explanation:**
- Automated backups with transaction logs allow restoring to any second within the retention period (up to 35 days) into a new DB instance
- Option A: Failover does not undo deletions since the standby is synchronized
- Option B: A monthly snapshot would lose a month of data
- Option C: A replica copies the deletion as well
- Ghi nhớ (VI): Khôi phục về thời điểm trước khi xóa = Point-in-time restore.

**References:** RDS point-in-time recovery
</details>

---

### Question 207
A stateless web tier running on many EC2 instances must keep user session data so any instance can serve any user. Which solution fits BEST?

A. Store sessions on instance store volumes  
B. Store sessions in local instance memory  
C. Store sessions in Amazon ElastiCache or DynamoDB  
D. Use sticky sessions only  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- Externalizing session state to ElastiCache (Redis) or DynamoDB keeps instances stateless and allows scaling and replacement without losing sessions
- Option A: Instance store is local and temporary
- Option B: Local memory is lost when an instance is replaced and is not shared
- Option D: Sticky sessions tie a user to one instance and lose the session if it fails
- Ghi nhớ (VI): Web stateless: lưu session ở ElastiCache/DynamoDB.

**References:** Amazon ElastiCache, DynamoDB
</details>

---

## Summary

**Total Questions**: 22  
**Topics Covered**:
- Amazon RDS (Multi-AZ, Read Replicas, Backups, Encryption)
- Amazon Aurora (Features, Read Replicas, Serverless)
- Amazon DynamoDB (Capacity Modes, Indexes, Streams, Transactions, DAX, Global Tables)
- Amazon ElastiCache (Redis vs Memcached)
- Amazon Redshift (Data Warehousing)
- Amazon DocumentDB (MongoDB-compatible)
- Amazon Neptune (Graph Database)
- Amazon Timestream (Time-Series)
- AWS Database Migration Service (DMS)
- Amazon Keyspaces (Cassandra-compatible)
- Amazon QLDB (Ledger Database)

**Exam Tips**:

**Database Selection**:
- **Relational (OLTP)**: RDS, Aurora
- **NoSQL Key-Value**: DynamoDB
- **NoSQL Document**: DocumentDB
- **Graph**: Neptune
- **Data Warehouse (OLAP)**: Redshift
- **Time-Series**: Timestream
- **In-Memory Cache**: ElastiCache

**RDS vs Aurora**:
- **Aurora**: Better performance, auto-scaling, more expensive
- **RDS**: Standard engines, simpler

**High Availability**:
- **RDS Multi-AZ**: Automatic failover, synchronous
- **Read Replicas**: Read scaling, asynchronous

**DynamoDB**:
- **GSI**: Query different attributes, add anytime
- **LSI**: Same partition key, create with table
- **Streams**: Track changes, trigger Lambda
- **Transactions**: ACID compliance
- **DAX**: Microsecond latency cache
- **Global Tables**: Multi-region replication

**ElastiCache**:
- **Redis**: Advanced features, persistence, replication
- **Memcached**: Simple, multi-threaded

**Migration**:
- **AWS DMS**: Minimal downtime migration
- **SCT**: Convert schema for heterogeneous migrations

**Capacity Planning**:
- **Predictable**: Provisioned capacity
- **Variable**: On-Demand or Auto Scaling
- **Intermittent**: Serverless (Aurora Serverless, DynamoDB On-Demand)

**Next Steps**:
- Understand use cases for each database type
- Know when to use Multi-AZ vs Read Replicas
- Memorize DynamoDB features and when to use them
- Practice database selection based on requirements
