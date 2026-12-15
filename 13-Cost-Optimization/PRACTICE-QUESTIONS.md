# Cost Optimization - Practice Questions

> **⚠️ DISCLAIMER:** These are **original practice questions** created for educational purposes based on AWS documentation. They are **NOT actual exam questions** from the AWS certification exam.

## Exam-Standard Questions (SAA-C03)

---

### Question 1
A company has a web application running on 20 EC2 instances that operate 24/7 with consistent usage. The instances have been running for 2 years and are expected to run for at least 2 more years. What is the MOST cost-effective pricing model?

A. On-Demand Instances  
B. 1-year Reserved Instances with No Upfront payment  
C. 3-year Reserved Instances with All Upfront payment  
D. Spot Instances  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- Steady-state workload running 24/7 is perfect for Reserved Instances
- 3-year term provides highest discount (up to 72%)
- All Upfront payment provides maximum savings
- Expected to run 2+ years, so 3-year commitment is justified
- On-Demand is most expensive
- Spot Instances can be interrupted
- 1-year RI provides lower discount than 3-year

**References:** Reserved Instances, Cost Optimization
</details>

---

### Question 2
A company runs batch processing jobs that can be interrupted and resumed without data loss. The jobs run for 4-6 hours daily. What is the MOST cost-effective compute option?

A. On-Demand Instances  
B. Reserved Instances  
C. Spot Instances  
D. Dedicated Hosts  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- Spot Instances provide up to 90% savings vs On-Demand
- Batch processing is fault-tolerant (can handle interruptions)
- Jobs can checkpoint and resume
- Perfect use case for Spot
- On-Demand is too expensive
- Reserved requires commitment (not needed for 4-6 hours daily)
- Dedicated Hosts are most expensive

**References:** Spot Instances, Fault-Tolerant Workloads
</details>

---

### Question 3
A solutions architect needs to reduce S3 storage costs for 500 TB of log data. Logs older than 30 days are rarely accessed but must be retained for 7 years for compliance. What should be done?

A. Keep all data in S3 Standard  
B. Use S3 lifecycle policies to transition data to S3 Glacier Deep Archive after 30 days  
C. Delete logs after 30 days  
D. Use S3 Intelligent-Tiering for all data  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- S3 Glacier Deep Archive is cheapest storage class ($0.00099/GB/month)
- Lifecycle policies automatically transition objects
- Meets 7-year retention requirement
- Transition after 30 days when access becomes rare
- S3 Standard costs $0.023/GB/month (23x more expensive)
- Deleting violates compliance
- Intelligent-Tiering costs more than Glacier Deep Archive

**Savings:** 500 TB × ($0.023 - $0.00099) × 12 months = ~$132,000/year

**References:** S3 Lifecycle Policies, S3 Glacier Deep Archive
</details>

---

### Question 4
An application uses a mix of EC2 instances (different families and sizes) across multiple regions, along with Fargate and Lambda. The usage is steady and predictable. Which pricing model provides the MOST flexibility and savings?

A. EC2 Reserved Instances  
B. Compute Savings Plans  
C. EC2 Instance Savings Plans  
D. On-Demand Instances  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Compute Savings Plans apply to EC2, Fargate, and Lambda
- Most flexible (any instance family, region, size)
- Up to 66% discount
- Automatically applies to eligible usage
- EC2 RIs only cover EC2, not Fargate/Lambda
- EC2 Instance Savings Plans limited to specific instance family
- On-Demand provides no discount

**References:** Compute Savings Plans, Flexible Pricing
</details>

---

### Question 5
A company wants to identify which EC2 instances are underutilized and could be downsized to reduce costs. Which AWS tool provides this recommendation?

A. AWS Budgets  
B. AWS Cost Explorer with Right-Sizing Recommendations  
C. AWS Trusted Advisor  
D. Both B and C  

<details>
<summary>Show Answer</summary>

**Answer: D**

**Explanation:**
- Cost Explorer provides right-sizing recommendations
- Trusted Advisor also provides underutilized instance recommendations
- Both analyze CloudWatch metrics (CPU, memory, network)
- Both suggest smaller instance types and estimate savings
- Budgets sets spending limits but doesn't analyze utilization
- Using both tools provides comprehensive insights

**References:** Cost Explorer, Trusted Advisor, Right-Sizing
</details>

---

### Question 6
A development team runs EC2 instances Monday-Friday, 9 AM-6 PM. The instances sit idle outside business hours. What is the MOST cost-effective approach?

A. Use Reserved Instances  
B. Use Spot Instances  
C. Use Instance Scheduler to automatically stop instances outside business hours  
D. Manually stop instances daily  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- Instance Scheduler automates start/stop based on schedules
- Running only 45 hours/week instead of 168 hours saves ~73%
- No manual intervention required
- Reserved Instances charge 24/7 whether running or not
- Spot Instances could be interrupted during work hours
- Manual stopping is error-prone and requires effort

**Savings:** Running 45/168 hours = 73% time savings

**References:** Instance Scheduler, Cost Optimization
</details>

---

### Question 7
A company has multiple AWS accounts and wants to get volume discounts and consolidated billing. What should they implement?

A. AWS Budgets  
B. AWS Cost Explorer  
C. AWS Organizations with consolidated billing  
D. AWS Marketplace  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- AWS Organizations enables consolidated billing
- Combines usage across all accounts for volume discounts
- Single bill for all accounts
- Shared Reserved Instances and Savings Plans
- Cost Explorer and Budgets are reporting tools
- Marketplace is for purchasing software

**References:** AWS Organizations, Consolidated Billing
</details>

---

### Question 8
An application stores 1 PB of data in S3 with unpredictable access patterns. Some objects are accessed frequently, others rarely. What is the MOST cost-effective storage solution?

A. S3 Standard for all objects  
B. S3 Intelligent-Tiering  
C. Manually move objects to different storage classes  
D. S3 Glacier for all objects  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- S3 Intelligent-Tiering automatically moves objects between access tiers
- Optimizes costs without manual intervention
- Monitoring fee: $0.0025/1000 objects
- No retrieval fees for Frequent/Infrequent tiers
- S3 Standard wastes money on infrequently accessed data
- Manual management is operationally intensive
- Glacier has retrieval delays for frequent access

**References:** S3 Intelligent-Tiering, Unknown Access Patterns
</details>

---

### Question 9
A company wants to forecast their AWS costs for the next 6 months based on current usage trends. Which tool should they use?

A. AWS Budgets  
B. AWS Cost Explorer with forecasting  
C. AWS Trusted Advisor  
D. AWS Cost and Usage Report  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Cost Explorer provides cost forecasting up to 12 months
- Based on historical usage patterns
- Interactive graphs showing predictions
- 80% confidence interval
- Budgets sets alerts but doesn't forecast
- Trusted Advisor provides recommendations
- Cost and Usage Report is for detailed analysis

**References:** Cost Explorer, Cost Forecasting
</details>

---

### Question 10
A company has 50 m5.large instances running continuously in us-east-1 with consistent usage. They want to purchase Reserved Instances. What type provides the highest discount?

A. Standard RI, 1-year, No Upfront  
B. Standard RI, 3-year, All Upfront  
C. Convertible RI, 3-year, All Upfront  
D. Convertible RI, 1-year, Partial Upfront  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Standard RIs provide higher discount than Convertible (up to 72%)
- 3-year term provides higher discount than 1-year
- All Upfront payment provides highest discount
- Consistent usage makes 3-year commitment viable
- Convertible RIs have lower discount (up to 54%)
- Partial/No Upfront have lower discounts

**References:** Reserved Instances, Discount Maximization
</details>

---

### Question 11
An RDS database runs continuously but only needs Multi-AZ during business hours for high availability. How can costs be optimized?

A. This is not possible; Multi-AZ cannot be toggled  
B. Disable Multi-AZ outside business hours, re-enable during business hours  
C. Use Aurora Serverless  
D. Use read replicas instead of Multi-AZ  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Multi-AZ can be enabled/disabled (causes brief downtime)
- For non-production databases, can disable outside business hours
- Reduces costs by ~50% when disabled
- Can be scripted/automated with Lambda
- Aurora Serverless has different use case
- Read replicas don't provide automatic failover

**Note:** This is only suitable for non-production workloads

**References:** RDS Multi-AZ, Cost Optimization
</details>

---

### Question 12
A company wants to track costs by department (Engineering, Marketing, Finance). How should they implement this?

A. Create separate AWS accounts for each department  
B. Use Cost Allocation Tags and activate them in the Billing console  
C. Use different regions for each department  
D. Create separate VPCs for each department  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Cost Allocation Tags enable tracking costs by custom dimensions
- Tag resources with "Department" key and values
- Activate tags in Billing console to appear in reports
- View costs grouped by department in Cost Explorer
- Separate accounts add management overhead
- Regions don't affect cost tracking
- VPCs don't enable cost tracking

**References:** Cost Allocation Tags, Cost Tracking
</details>

---

### Question 13
A Lambda function is configured with 3008 MB memory but only uses 512 MB. The function runs 10 million times per month. What should be done to optimize costs?

A. Increase memory to 10 GB  
B. Reduce memory allocation to 512 MB  
C. Switch to EC2  
D. Keep current configuration  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Lambda charges based on GB-seconds (memory × duration)
- Allocating 3008 MB when only 512 MB is used wastes money
- Reducing to 512 MB reduces costs ~6x
- Right-sizing memory is critical for Lambda cost optimization
- Increasing memory increases costs
- EC2 adds operational overhead
- Current configuration is wasteful

**Calculation:** 3008 MB vs 512 MB = 5.86x cost reduction

**References:** Lambda Pricing, Right-Sizing
</details>

---

### Question 14
A company has Reserved Instances that are expiring soon. They want to know if they should renew. Which Cost Explorer feature helps with this decision?

A. Cost forecasting  
B. Reserved Instance Utilization report  
C. Right-sizing recommendations  
D. Savings Plans recommendations  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- RI Utilization report shows how much Reserved capacity is used
- High utilization (>80%) indicates RI should be renewed
- Low utilization suggests downsizing or not renewing
- Also shows RI Coverage (what % of usage is covered)
- Cost forecasting predicts future costs
- Right-sizing is for instance size optimization
- Savings Plans recommendations compare to RIs

**References:** Reserved Instance Utilization, Cost Explorer
</details>

---

### Question 15
Data transfer costs are high for a web application serving static content globally. How can data transfer costs be reduced?

A. Use S3 Transfer Acceleration  
B. Use CloudFront as a CDN  
C. Move data to Glacier  
D. Use larger EC2 instances  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- CloudFront reduces data transfer from origin
- Caches content at edge locations globally
- Data transfer from CloudFront to users is cheaper than from EC2/S3
- Free data transfer from S3/EC2 to CloudFront
- S3 Transfer Acceleration accelerates uploads, doesn't reduce costs
- Glacier is for archival, not active content
- Instance size doesn't affect transfer costs

**References:** CloudFront, Data Transfer Costs
</details>

---

### Question 16
A company wants to set a budget of $10,000/month and receive alerts at 80% and 100% of budget. Which service should be used?

A. AWS Cost Explorer  
B. AWS Budgets  
C. CloudWatch Alarms  
D. AWS Trusted Advisor  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- AWS Budgets creates custom cost and usage budgets
- Set thresholds (80%, 100%) for alerts
- Sends SNS notifications when thresholds are exceeded
- Can set monthly, quarterly, or annual budgets
- Cost Explorer analyzes costs but doesn't alert
- CloudWatch monitors resources, not costs
- Trusted Advisor provides recommendations

**References:** AWS Budgets, Cost Alerts
</details>

---

### Question 17
A company has a mix of Convertible and Standard Reserved Instances. They want to change instance families due to application changes. Which RIs can be modified?

A. Only Standard RIs  
B. Only Convertible RIs  
C. Both can be modified  
D. Neither can be modified  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Convertible RIs can change instance family, OS, and tenancy
- Provides flexibility for changing requirements
- Standard RIs cannot change instance family
- Standard RIs can only change instance size within same family
- Trade-off: Convertible RIs have lower discount (54% vs 72%)

**References:** Reserved Instances, Convertible vs Standard
</details>

---

### Question 18
A database requires 3000 IOPS consistently. Currently using GP3 with 16,000 IOPS provisioned. What should be done to optimize costs?

A. Switch to GP2  
B. Reduce provisioned IOPS to 3000 on GP3  
C. Switch to Magnetic storage  
D. Keep current configuration  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- GP3 allows independent provisioning of IOPS
- Reduce from 16,000 to 3,000 IOPS to reduce costs
- Still provides required performance
- GP2 IOPS scale with volume size (less flexible)
- Magnetic storage has unpredictable performance
- Current configuration over-provisions by 5x

**References:** EBS GP3, Cost Optimization
</details>

---

### Question 19
A company wants to identify unused EBS volumes and old snapshots to reduce costs. Which tools can help?

A. AWS Trusted Advisor only  
B. AWS Cost Explorer only  
C. Both Trusted Advisor and custom scripts/AWS Config  
D. AWS Budgets  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- Trusted Advisor identifies unattached EBS volumes
- Custom scripts can identify old snapshots
- AWS Config Rules can detect unattached volumes
- Combine multiple approaches for comprehensive cleanup
- Cost Explorer shows costs but doesn't identify unused resources
- Budgets sets limits but doesn't identify waste

**References:** Trusted Advisor, Resource Cleanup
</details>

---

### Question 20
A company runs a web application with unpredictable traffic that can spike 10x instantly. They want to minimize costs while ensuring performance. What architecture should be used?

A. Fixed number of EC2 On-Demand instances  
B. EC2 Auto Scaling with target tracking + Spot Instances  
C. Large Reserved Instances  
D. Manual scaling with CloudWatch alarms  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Auto Scaling automatically adjusts capacity based on demand
- Target tracking scales based on metrics (CPU, requests, etc.)
- Spot Instances reduce costs (up to 90%) for scale-out capacity
- Can combine On-Demand (baseline) + Spot (spikes)
- Fixed capacity wastes money during low traffic
- Reserved Instances charge for capacity even if unused
- Manual scaling is slow and error-prone

**References:** Auto Scaling, Spot Instances, Cost Optimization
</details>

---

### Question 101
A company has run a production Amazon RDS database at steady load for years and will continue for at least one more year. How can it reduce cost the MOST?

A. Purchase RDS Reserved Instances  
B. Switch to Spot Instances  
C. Use Compute Savings Plans  
D. Use S3 Intelligent-Tiering  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- RDS Reserved Instances give a significant discount for a 1 or 3-year commitment on steady usage
- Option B: Spot is not available for RDS
- Option C: Compute Savings Plans cover EC2, Fargate and Lambda but not RDS
- Option D: Intelligent-Tiering is for S3 objects
- Ghi nhớ (VI): RDS ổn định lâu dài = RDS Reserved Instances (Savings Plans không áp dụng cho RDS).

**References:** Amazon RDS Reserved Instances
</details>

---

### Question 102
A company suspects many of its EC2 instances are over-provisioned. Which service gives right-sizing recommendations based on utilization?

A. AWS Compute Optimizer  
B. AWS Budgets  
C. AWS Artifact  
D. Amazon Route 53  

<details>
<summary>Show Answer</summary>

**Answer: A**

**Explanation:**
- Compute Optimizer analyzes historical utilization and recommends optimal instance types and sizes
- Option B: Budgets sets spending thresholds and alerts
- Option C: Artifact provides compliance reports
- Option D: Route 53 is DNS
- Ghi nhớ (VI): Gợi ý đổi cỡ instance = Compute Optimizer.

**References:** AWS Compute Optimizer
</details>

---

### Question 103
Private-subnet instances send terabytes to Amazon S3 through a NAT Gateway and data processing charges are high. How can the cost be reduced?

A. Add a second NAT Gateway  
B. Create an S3 gateway VPC endpoint  
C. Move to a larger instance type  
D. Enable S3 Transfer Acceleration  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Gateway endpoints for S3 have no charge and remove traffic from the NAT Gateway, eliminating its data processing fees for that traffic
- Option A: A second NAT Gateway adds cost
- Option C: Instance size does not affect NAT charges
- Option D: Transfer Acceleration adds cost
- Ghi nhớ (VI): Giảm phí NAT khi truy cập S3 = Gateway endpoint.

**References:** VPC Gateway Endpoints, NAT Gateway pricing
</details>

---

### Question 104
Finance wants to see AWS cost broken down by project and team (chargeback). What should be done?

A. Create a separate AWS account for every employee  
B. Activate cost allocation tags and use AWS Cost Explorer  
C. Use AWS Trusted Advisor  
D. Enable AWS Shield  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- Tag resources by project or team, activate them as cost allocation tags, and analyze the costs in Cost Explorer or Cost and Usage Reports
- Option A: One account per employee is impractical
- Option C: Trusted Advisor gives recommendations, not cost breakdown by tag
- Option D: Shield is DDoS protection
- Ghi nhớ (VI): Chia chi phí theo dự án/nhóm = cost allocation tags + Cost Explorer.

**References:** Cost allocation tags, AWS Cost Explorer
</details>

---

### Question 201
A company wants to reduce EC2 cost for a compute-intensive workload that runs on Linux and can be recompiled for Arm. Which instance option gives better price performance?

A. Dedicated Hosts  
B. Previous generation instances  
C. Larger x86 instances  
D. AWS Graviton-based instances  

<details>
<summary>Show Answer</summary>

**Answer: D**

**Explanation:**
- Graviton processors are AWS-designed Arm chips that provide better price performance than comparable x86 instances for many workloads
- Option A: Dedicated Hosts cost more
- Option B: Older generations usually offer worse price performance
- Option C: Larger instances increase cost
- Ghi nhớ (VI): Giảm chi phí tính toán = instance Graviton (Arm).

**References:** AWS Graviton
</details>

---

### Question 202
A company uses gp2 EBS volumes and wants to lower storage cost while setting IOPS independently of volume size. What should it do?

A. Use instance store  
B. Migrate the volumes to gp3  
C. Migrate to sc1  
D. Migrate to io2  

<details>
<summary>Show Answer</summary>

**Answer: B**

**Explanation:**
- gp3 costs less per GB than gp2 and lets you provision IOPS and throughput independently of size
- Option A: Instance store is not persistent
- Option C: sc1 is cold HDD and not suitable for general workloads
- Option D: io2 is more expensive and meant for the most demanding workloads
- Ghi nhớ (VI): gp3 rẻ hơn gp2 và chỉnh IOPS độc lập.

**References:** Amazon EBS gp3
</details>

---

### Question 203
An application serves large files from an S3 bucket to users worldwide and data transfer out of S3 is expensive. How can the cost be reduced and performance improved?

A. Increase the instance size  
B. Move the bucket to another Region  
C. Serve the files through Amazon CloudFront  
D. Use S3 Glacier  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- CloudFront caches content at edge locations, reducing requests to the origin, and data transfer from S3 to CloudFront is not charged
- Option A: Instance size does not affect data transfer pricing
- Option B: Moving the bucket does not reduce transfer out
- Option D: Glacier is for archival data
- Ghi nhớ (VI): Giảm phí egress từ S3 = đặt CloudFront phía trước.

**References:** Amazon CloudFront cost optimization
</details>

---

### Question 204
A function runs only a few times a day for a few seconds. Which compute choice is the MOST cost-effective?

A. A Dedicated Host  
B. A Reserved Instance  
C. AWS Lambda  
D. An EC2 instance running 24/7  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- Lambda charges only for requests and execution time, so sporadic workloads cost very little
- Option A: Dedicated Hosts are expensive
- Option B: Reserved Instances commit to constant capacity
- Option D: An always-on instance pays for idle time
- Ghi nhớ (VI): Chạy thưa thớt = Lambda (trả theo lần chạy).

**References:** AWS Lambda pricing
</details>

---

### Question 205
A company wants to identify idle load balancers, unattached EBS volumes and underutilized EC2 instances that are costing money. Which tool provides these checks?

A. AWS Artifact  
B. AWS Shield  
C. AWS Trusted Advisor cost optimization checks  
D. AWS Direct Connect  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- Trusted Advisor inspects the account and flags idle or underutilized resources (the full set of checks requires a Business or Enterprise support plan)
- Option A: Artifact provides compliance reports
- Option B: Shield protects from DDoS
- Option D: Direct Connect is a network link
- Ghi nhớ (VI): Tìm tài nguyên nhàn rỗi gây tốn tiền = Trusted Advisor.

**References:** AWS Trusted Advisor
</details>

---

### Question 206
Applications upload large files to S3 and many multipart uploads are abandoned, leaving unused parts that incur storage charges. How can this cost be eliminated automatically?

A. Enable versioning  
B. Enable Transfer Acceleration  
C. Enable S3 Object Lock  
D. Add a lifecycle rule to abort incomplete multipart uploads  

<details>
<summary>Show Answer</summary>

**Answer: D**

**Explanation:**
- A lifecycle rule can abort incomplete multipart uploads after a number of days so the stored parts are deleted
- Option A: Versioning would keep more data
- Option B: Transfer Acceleration adds cost
- Option C: Object Lock prevents deletion
- Ghi nhớ (VI): Dọn phần upload dang dở = lifecycle abort incomplete multipart upload.

**References:** S3 Lifecycle, multipart uploads
</details>

---

### Question 207
A company wants recommendations on how many Savings Plans to buy based on its past usage. Which tool provides this?

A. Amazon Inspector  
B. AWS Config  
C. AWS Cost Explorer Savings Plans recommendations  
D. AWS X-Ray  

<details>
<summary>Show Answer</summary>

**Answer: C**

**Explanation:**
- Cost Explorer analyzes historical usage and recommends Savings Plans and Reserved Instance purchases
- Option A: Inspector scans for vulnerabilities
- Option B: Config tracks configuration
- Option D: X-Ray traces requests
- Ghi nhớ (VI): Gợi ý mua Savings Plans theo lịch sử = Cost Explorer.

**References:** AWS Cost Explorer recommendations
</details>

---

## Summary

### Key Concepts Tested:
1. **EC2 Pricing Models**: On-Demand, Reserved, Savings Plans, Spot, Dedicated
2. **Reserved Instances**: Standard vs Convertible, payment options, discounts
3. **Savings Plans**: Compute vs EC2 Instance, flexibility
4. **Spot Instances**: Use cases, interruption handling, savings
5. **S3 Cost Optimization**: Storage classes, lifecycle policies
6. **Cost Management Tools**: Cost Explorer, Budgets, Trusted Advisor
7. **Right-Sizing**: Identifying underutilized resources
8. **Cost Allocation Tags**: Tracking costs by department/project
9. **Data Transfer Costs**: CloudFront, inter-region transfers
10. **Instance Scheduler**: Stopping resources outside business hours

### Exam Tips:
- ✅ Steady 24/7 workloads → Reserved Instances or Savings Plans (up to 72% savings)
- ✅ Fault-tolerant batch processing → Spot Instances (up to 90% savings)
- ✅ Unpredictable/mixed workloads → Compute Savings Plans (most flexible)
- ✅ Dev/test environments → Instance Scheduler (stop outside hours)
- ✅ Infrequent access after 30 days → S3 Glacier Deep Archive
- ✅ Unknown access patterns → S3 Intelligent-Tiering
- ✅ Cost tracking by department → Cost Allocation Tags
- ✅ Identify underutilized resources → Cost Explorer Right-Sizing + Trusted Advisor
- ✅ Budget alerts → AWS Budgets
- ✅ Standard RI (72%) vs Convertible RI (54%) discount
- ✅ CloudFront reduces data transfer costs
- ✅ 3-year All Upfront provides maximum RI discount

