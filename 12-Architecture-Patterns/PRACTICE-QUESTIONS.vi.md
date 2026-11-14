# Các Mẫu Thiết Kế Kiến Trúc (Architecture Patterns) - Câu Hỏi Luyện Tập

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi luyện tập nguyên bản** được biên soạn cho mục đích học tập dựa trên tài liệu AWS. Đây **KHÔNG phải là đề thi thật** từ kỳ thi chứng chỉ của AWS.

## Bộ Câu Hỏi Chuẩn Kỳ Thi (SAA-C03)

---

### Câu Hỏi 1
Một công ty cần triển khai một ứng dụng web có khả năng đáp ứng lượng truy cập tăng đột biến không dự đoán trước và giảm thiểu tối đa gánh nặng vận hành hạ tầng. Ứng dụng phải có khả năng tự động co giãn và áp dụng mô hình tính phí theo mức sử dụng thực tế (pay-per-use). Kiến trúc nào sau đây là PHÙ HỢP NHẤT?

A. Các phiên bản EC2 kết hợp Auto Scaling Group đặt sau Application Load Balancer (ALB)  
B. Kiến trúc Serverless kết hợp S3, CloudFront, API Gateway, Lambda và DynamoDB  
C. Các container ECS chạy trên dàn EC2 instances  
D. Các phiên bản EC2 với cơ chế điều chỉnh quy mô thủ công  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Kiến trúc Serverless hoàn toàn tự động mở rộng theo lưu lượng thực tế và chỉ tính tiền khi có request/code thực thi (pay-per-use).
- S3 và CloudFront phục vụ nội dung tĩnh tối ưu độ trễ.
- API Gateway kết hợp Lambda đảm nhận logic tính toán (tự động co giãn tức thì).
- DynamoDB ở chế độ On-Demand tự co giãn dung lượng đọc/ghi.
- Hoàn toàn không tốn công sức quản trị hệ điều hành hay máy chủ (Zero operational overhead).
- Phương án A vẫn phát sinh chi phí duy trì EC2/ALB ngay cả khi không có tải.
- Phương án C yêu cầu bảo trì hạ tầng cụm container.
- Phương án D chậm chạp và cần can thiệp thủ công.

**Tài liệu tham khảo:** Serverless Architecture, Auto Scaling
</details>

---

### Câu Hỏi 2
Một kiến trúc sư giải pháp đang thiết kế một ứng dụng có tính sẵn sàng cao (High Availability) có khả năng tiếp tục hoạt động bình thường ngay cả khi toàn bộ một Availability Zone (AZ) gặp sự cố. Yêu cầu thời gian phục hồi (RTO) phải dưới 5 phút. Mô hình kiến trúc nào nên được áp dụng?

A. Triển khai trên một AZ duy nhất kết hợp tự động sao lưu định kỳ  
B. Triển khai Đa vùng khả dụng (Multi-AZ) kết hợp Auto Scaling Group và Application Load Balancer (ALB)  
C. Nhân bản dữ liệu xuyên khu vực (Cross-Region replication) kết hợp chuyển đổi dự phòng thủ công  
D. Triển khai trong một Region duy nhất với bản chụp snapshot hàng ngày  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Kiến trúc Multi-AZ mang lại khả năng tự động chuyển đổi dự phòng (automatic failover).
- ALB tự động phát hiện instance lỗi và phân phối lưu lượng sang các AZ còn hoạt động bình thường.
- Auto Scaling Group tự động thay thế và khởi chạy các instance mới ở các AZ lành mạnh.
- Hoàn toàn đáp ứng chỉ tiêu RTO < 5 phút mà không cần can thiệp thủ công.
- Phương án A và D không có khả năng sống sót khi AZ bị sập.
- Phương án C có RTO quá dài do phải chờ người vận hành thao tác thủ công.

**Tài liệu tham khảo:** Multi-AZ Architecture, High Availability
</details>

---

### Câu Hỏi 3
Một công ty muốn xây dựng giải pháp khôi phục sau thảm họa (Disaster Recovery - DR) cho cơ sở dữ liệu môi trường production. Họ có thể chấp nhận mất mát tối đa 1 giờ dữ liệu (RPO = 1 giờ) và thời gian khôi phục hệ thống trong vòng 4 giờ (RTO = 4 giờ). Chiến lược DR nào mang lại HIỆU QUẢ CHI PHÍ CAO NHẤT?

A. Multi-site active-active  
B. Warm standby  
C. Pilot light  
D. Backup and restore  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Chiến lược Pilot Light duy trì các dịch vụ cốt lõi quan trọng nhất (như nhân bản dữ liệu database liên tục sang Region dự phòng), trong khi hạ tầng máy chủ ứng dụng (compute) vẫn tắt để tiết kiệm chi phí.
- RPO: Đạt mức vài phút (nhờ cơ chế database replication liên tục).
- RTO: Vài chục phút đến vài giờ (thời gian khởi tạo và mở rộng dàn máy chủ compute từ template CloudFormation/AMI).
- Chi phí rẻ hơn rất nhiều so với Warm Standby và Multi-Site.
- Đáp ứng hoàn hảo yêu cầu RPO 1 giờ và RTO 4 giờ của bài toán.
- Multi-Site và Warm Standby gây lãng phí chi phí không cần thiết.
- Backup and restore thông thường có thể vượt quá RTO 4 giờ khi phải restore cơ sở dữ liệu dung lượng lớn.

**Tài liệu tham khảo:** Disaster Recovery Strategies, Pilot Light
</details>

---

### Câu Hỏi 4
Một ứng dụng ghi nhận tải đọc dữ liệu (database read load) rất cao. Dữ liệu này được người dùng đọc liên tục nhưng rất hiếm khi bị cập nhật sửa đổi. Chiến lược bộ nhớ đệm (caching) nào nên được triển khai để giải tỏa tải cho cơ sở dữ liệu?

A. Bộ nhớ đệm Write-through  
B. Mô hình Cache-aside (Lazy Loading) kết hợp Amazon ElastiCache  
C. Chỉ cấu hình Connection Pooling cho cơ sở dữ liệu  
D. Nâng cấp kích thước instance cơ sở dữ liệu lớn hơn  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Mô hình Cache-aside (Lazy Loading) là giải pháp chuẩn mực cho các workload đọc nhiều (read-heavy): ứng dụng kiểm tra cache trước, nếu cache miss mới đọc từ database và ghi kết quả vào cache.
- ElastiCache (Redis/Memcached) lưu dữ liệu trực tiếp trong bộ nhớ RAM, giảm tới 90%+ số lượng truy vấn đè lên database gốc.
- Tiết kiệm chi phí hơn nhiều so với việc nâng cấp cấu hình máy chủ DB.
- Write-through phù hợp cho khối lượng ghi nhiều để đảm bảo cache luôn đồng bộ ngay lúc ghi.
- Connection pooling chỉ tối ưu việc tái sử dụng kết nối mạng, không lưu cache dữ liệu.

**Tài liệu tham khảo:** Caching Strategies, ElastiCache
</details>

---

### Câu Hỏi 5
Một công ty đang xây dựng kiến trúc Microservices và cần tách rời (decouple) các dịch vụ độc lập nhằm xử lý các đợt lưu lượng tăng đột biến mà không làm thất lạc bất kỳ thông điệp nào. Mô hình dịch vụ AWS nào nên được sử dụng?

A. Gọi trực tiếp API HTTP/REST giữa các dịch vụ  
B. Sử dụng hàng đợi Amazon SQS ở giữa các dịch vụ  
C. Dùng chung một cơ sở dữ liệu tập trung cho tất cả dịch vụ  
D. Trao đổi thông điệp qua tệp trung gian lưu trên S3  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Amazon SQS cung cấp cơ chế hàng đợi bất đồng bộ, giúp ghép nối lỏng (loose coupling) và đệm tải giữa các dịch vụ.
- Thông điệp được lưu trữ an toàn và bền bỉ trong hàng đợi, không bao giờ bị mất ngay cả khi dịch vụ tiêu thụ (consumer) bị quá tải hoặc tạm thời ngoại tuyến.
- Các dịch vụ có thể mở rộng và tiêu thụ dữ liệu theo tốc độ riêng của mình.
- Gọi API trực tiếp tạo ra sự ghép nối chặt (tight coupling) và dễ gây lỗi lan truyền khi quá tải.
- Dùng chung database vi phạm nguyên tắc cơ bản của Microservices (Database per Service).

**Tài liệu tham khảo:** Microservices Architecture, SQS Decoupling
</details>

---

### Câu Hỏi 6
Một kiến trúc sư giải pháp cần thiết kế một hệ thống tiếp nhận sự kiện từ nhiều nguồn khác nhau (Amazon S3, DynamoDB, các ứng dụng tùy chỉnh) và định tuyến chúng đến các đích đến khác nhau dựa trên nội dung chi tiết của từng sự kiện. Dịch vụ nào là PHÙ HỢP NHẤT?

A. Amazon SQS  
B. Amazon SNS  
C. Amazon EventBridge  
D. AWS Step Functions  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Amazon EventBridge là một serverless event bus mạnh mẽ chuyên dùng để định tuyến sự kiện.
- Hỗ trợ tiếp nhận sự kiện từ dịch vụ AWS, ứng dụng SaaS bên ngoài và ứng dụng tùy biến.
- Cho phép thiết lập các luật (rules) lọc sự kiện nâng cao dựa trên nội dung JSON payload (Content-based filtering).
- Tích hợp sẵn với hơn 90 dịch vụ đích của AWS.
- SQS là hàng đợi điểm-tới-điểm, không hỗ trợ lọc định tuyến đa nguồn.
- SNS là mô hình pub/sub nhưng khả năng lọc theo nội dung hạn chế hơn.
- Step Functions dùng để điều phối luồng quy trình làm việc (state machine), không phải bus định tuyến sự kiện trung tâm.

**Tài liệu tham khảo:** Event-Driven Architecture, EventBridge
</details>

---

### Câu Hỏi 7
Một công ty muốn tối ưu hóa chi phí tối đa cho một tác vụ xử lý theo lô (batch processing) chạy hàng đêm. Tác vụ này có khả năng chịu lỗi và chấp nhận bị gián đoạn bất ngờ giữa chừng. Lựa chọn tính toán nào nên được sử dụng?

A. Phiên bản EC2 On-Demand  
B. Reserved Instances (Phiên bản bảo lưu)  
C. Spot Instances  
D. Dedicated Hosts (Máy chủ chuyên dụng)  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Spot Instances tận dụng phần cứng nhàn rỗi của AWS với mức chiết khấu cực sâu (tiết kiệm lên tới 90% so với On-Demand).
- Spot Instances có thể bị AWS thu hồi với thông báo trước 2 phút, cực kỳ lý tưởng cho các tác vụ xử lý theo lô chịu lỗi (fault-tolerant, checkpointable).
- Là phương án tính toán rẻ nhất trong trường hợp này.
- On-Demand và Dedicated Hosts đắt hơn nhiều.
- Reserved Instances yêu cầu cam kết thời hạn 1-3 năm liên tục, không tối ưu cho tải chỉ chạy vài tiếng ban đêm.

**Tài liệu tham khảo:** Cost Optimization, Spot Instances
</details>

---

### Câu Hỏi 8
Một ứng dụng yêu cầu độ trễ phản hồi dưới 1 phần nghìn giây (sub-millisecond) cho các truy vấn cơ sở dữ liệu. Mô hình truy cập dữ liệu hoàn toàn tuân theo dạng khóa - giá trị (key-value). Giải pháp cơ sở dữ liệu nào nên được sử dụng?

A. Amazon RDS kết hợp Read Replicas  
B. Amazon DynamoDB kết hợp DAX (DynamoDB Accelerator)  
C. Amazon Aurora  
D. Amazon Redshift  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Amazon DynamoDB Accelerator (DAX) cung cấp bộ nhớ đệm trong RAM gắn trực tiếp phía trước bảng DynamoDB, mang lại độ trễ phản hồi ở mức **micro-giây (microsecond)**, vượt xa yêu cầu sub-millisecond.
- Mô hình truy cập key-value là thế mạnh số một của DynamoDB.
- RDS và Aurora có độ trễ thông thường ở mức một vài mili-giây (millisecond).
- Redshift là kho phân tích dữ liệu OLAP, không dùng cho tác vụ vận hành trực tuyến đòi hỏi độ trễ thấp.

**Tài liệu tham khảo:** DynamoDB DAX, Low Latency
</details>

---

### Câu Hỏi 9
Một ứng dụng toàn cầu cần phân phối các nội dung tệp tĩnh với độ trễ thấp nhất có thể cho người dùng trên toàn thế giới. Kiến trúc nào nên được triển khai?

A. Triển khai các máy chủ EC2 tại nhiều Region khác nhau  
B. Lưu trữ trên S3 kết hợp mạng phân phối nội dung Amazon CloudFront  
C. S3 kết hợp sao chép xuyên vùng (Cross-Region Replication)  
D. Cấu hình Application Load Balancer (ALB) tại nhiều Region  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Amazon CloudFront là mạng phân phối nội dung (CDN) toàn cầu với hơn 400+ Edge Locations (PoP) phủ khắp các châu lục.
- Tự động lưu cache nội dung tĩnh tại các vị trí gần người dùng nhất, mang lại độ trễ thấp nhất.
- S3 đóng vai trò Origin lưu trữ an toàn, chi phí thấp.
- EC2 và ALB không có mạng lưới Edge caching rộng lớn và phát sinh chi phí vận hành máy chủ lớn.
- S3 CRR giúp sao chép bucket nhưng người dùng vẫn phải tải trực tiếp từ Region, không nhanh bằng CloudFront Edge Cache.

**Tài liệu tham khảo:** CloudFront, Global Architecture
</details>

---

### Câu Hỏi 10
Một ứng dụng web 3 tầng gồm có tầng trình diễn (Presentation), tầng ứng dụng (Application) và tầng cơ sở dữ liệu (Database). Cơ sở dữ liệu chứa thông tin khách hàng nhạy cảm. Để đảm bảo an toàn bảo mật, các tầng nên được bố trí vào mạng subnet như thế nào?

A. Đặt tất cả các tầng vào Public Subnets  
B. Đặt tất cả các tầng vào Private Subnets  
C. Tầng trình diễn ở Public Subnet, tầng ứng dụng và cơ sở dữ liệu ở Private Subnets  
D. Tầng trình diễn và ứng dụng ở Public Subnet, chỉ cơ sở dữ liệu ở Private Subnet  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Tầng trình diễn (Load Balancer hoặc Web server tiếp nhận kết nối bên ngoài) bắt buộc phải nằm trong Public Subnet để tiếp nhận lưu lượng từ Internet.
- Tầng ứng dụng (logic xử lý backend) không cần nhận kết nối trực tiếp từ Internet nên phải đặt trong Private Subnet (truy cập Internet qua NAT Gateway nếu cần tải bản vá).
- Tầng cơ sở dữ liệu chứa dữ liệu nhạy cảm phải được cô lập tuyệt đối trong Private Subnet và không có route ra Internet.
- Áp dụng triệt để nguyên tắc an ninh phòng thủ theo chiều sâu (Defense-in-Depth).

**Tài liệu tham khảo:** Three-Tier Architecture, Security Best Practices
</details>

---

### Câu Hỏi 11
Một công ty cần điều phối một quy trình làm việc phức tạp gồm nhiều hàm AWS Lambda thực thi tuần tự và song song, tích hợp khả năng bắt lỗi tự động và thử lại (retry logic). Dịch vụ nào nên được sử dụng?

A. Amazon EventBridge  
B. Amazon SNS với các subscription Lambda  
C. AWS Step Functions  
D. Amazon SQS với các trigger gọi Lambda  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- AWS Step Functions là dịch vụ điều phối serverless dựa trên máy trạng thái (state machines), chuyên dùng để kết nối và điều phối các hàm Lambda và các dịch vụ AWS khác.
- Tích hợp sẵn cơ chế xử lý lỗi (error handling), bắt ngoại lệ (Catch) và tự động thử lại có giãn cách (Retry with exponential backoff).
- Cung cấp giao diện trực quan trực quan hóa toàn bộ luồng quy trình nghiệp vụ.
- EventBridge chỉ định tuyến sự kiện.
- SNS và SQS không có khả năng theo dõi trạng thái luồng hay điều phối tuần tự.

**Tài liệu tham khảo:** Step Functions, Serverless Orchestration
</details>

---

### Câu Hỏi 12
Một ứng dụng được triển khai trên nhiều AWS Region cần một cơ sở dữ liệu hỗ trợ ghi dữ liệu đồng thời ở tất cả các Region (multi-region writes) với khả năng tự động xử lý xung đột. Cơ sở dữ liệu nào nên được sử dụng?

A. Amazon RDS kết hợp Cross-Region Read Replicas  
B. Amazon Aurora Global Database  
C. Amazon DynamoDB Global Tables  
D. Amazon Redshift kết hợp Cross-Region Snapshots  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- DynamoDB Global Tables hỗ trợ mô hình Multi-Active (Active-Active) toàn cầu, cho phép ghi và đọc dữ liệu tại bất kỳ Region nào.
- Dữ liệu được tự động nhân bản 2 chiều giữa các Region với cơ chế giải quyết xung đột tự động (last-writer-wins).
- RDS Read Replicas chỉ hỗ trợ đọc, không hỗ trợ ghi đa vùng.
- Aurora Global Database có một Primary Region duy nhất nhận quyền ghi (writes), các Region phụ chỉ nhận đọc.
- Redshift phục vụ kho dữ liệu OLAP.

**Tài liệu tham khảo:** DynamoDB Global Tables, Multi-Region Architecture
</details>

---

### Câu Hỏi 13
Một công ty muốn triển khai mô hình nhắn tin Pub/Sub (Publish/Subscribe), trong đó khi một thông điệp được tạo ra thì nhiều ứng dụng tiêu thụ (consumers) khác nhau sẽ đồng thời nhận được bản sao của thông điệp đó. Dịch vụ nào nên được lựa chọn?

A. Amazon SQS Standard Queue  
B. Amazon SQS FIFO Queue  
C. Amazon SNS  
D. Amazon Kinesis Data Streams  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Amazon SNS là dịch vụ nhắn tin chuẩn Pub/Sub (Publish/Subscribe).
- Khi publisher gửi thông điệp tới một SNS Topic, SNS sẽ tự động đẩy (push) thông điệp đó đến tất cả các subscriber đã đăng ký (fan-out pattern).
- SQS là mô hình hàng đợi điểm-tới-điểm (mỗi message chỉ được xử lý bởi một consumer duy nhất trước khi bị xóa).
- Kinesis là dịch vụ truyền phát luồng dữ liệu liên tục.

**Tài liệu tham khảo:** SNS, Pub/Sub Pattern
</details>

---

### Câu Hỏi 14
Một ứng dụng cần xử lý các hình ảnh do người dùng tải lên: thay đổi kích thước, áp dụng bộ lọc và cập nhật kết quả vào cơ sở dữ liệu. Quá trình xử lý này có thể mất vài phút. Kiến trúc nào đảm bảo quá trình xử lý diễn ra tin cậy và không bị gián đoạn?

A. API Gateway → Lambda (xử lý trực tiếp đồng bộ)  
B. API Gateway → Lambda → S3 → Lambda (kích hoạt bất đồng bộ bởi sự kiện S3) → DynamoDB  
C. Các máy chủ EC2 liên tục thăm dò (polling) bucket S3  
D. Tải tệp tin trực tiếp lên một máy chủ EC2 để xử lý  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Đây là mẫu kiến trúc hướng sự kiện bất đồng bộ chuẩn mực (Event-Driven Asynchronous Processing).
- Tệp được lưu an toàn vào S3, sự kiện `ObjectCreated` của S3 sẽ tự động kích hoạt Lambda xử lý ảnh ở chế độ bất đồng bộ.
- Lambda hỗ trợ thời gian thực thi lên đến 15 phút, thoải mái cho các tác vụ xử lý vài phút.
- Phương án A sẽ gặp lỗi ngay lập tức vì API Gateway có giới hạn thời gian chờ tối đa (timeout) là 29 giây.
- Phương án C polling thủ công gây lãng phí tài nguyên CPU và chi phí API call.
- Phương án D có điểm nghẽn đơn độc và không tự co giãn.

**Tài liệu tham khảo:** Event-Driven Architecture, Asynchronous Processing
</details>

---

### Câu Hỏi 15
Một ứng dụng tài chính yêu cầu các giao dịch phải tuân thủ nghiêm ngặt chuẩn ACID trên nhiều bảng dữ liệu quan hệ. Cơ sở dữ liệu đồng thời phải có khả năng mở rộng quy mô phục vụ lưu lượng đọc rất lớn. Giải pháp cơ sở dữ liệu nào nên được sử dụng?

A. Amazon DynamoDB  
B. Amazon Aurora kết hợp Read Replicas  
C. Amazon Redshift  
D. Amazon ElastiCache  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Amazon Aurora là hệ quản trị cơ sở dữ liệu quan hệ tương thích MySQL/PostgreSQL, hỗ trợ đầy đủ các giao dịch ACID phức tạp xuyên bảng.
- Aurora hỗ trợ tự động mở rộng lên tới 15 Read Replicas dùng chung lớp lưu trữ phân tán, đáp ứng tải đọc cực lớn với độ trễ nhân bản cực thấp (< 100ms).
- DynamoDB là NoSQL, không tối ưu cho giao dịch ACID phức tạp trên nhiều bảng quan hệ khác nhau.
- Redshift chuyên phân tích dữ liệu lớn theo lô (OLAP), không phù hợp cho giao dịch tài chính trực tuyến (OLTP).
- ElastiCache chỉ đóng vai trò bộ nhớ đệm, không phải database lưu trữ chính.

**Tài liệu tham khảo:** Aurora, ACID Transactions
</details>

---

### Câu Hỏi 16
Một công ty cần đảm bảo ứng dụng web của họ có thể chống chịu được lưu lượng người dùng tăng đột ngột gấp 10 lần trong các sự kiện mở bán sản phẩm đặc biệt. Mẫu thiết kế kiến trúc nào nên được triển khai để đáp ứng tốt nhất?

A. Giữ nguyên cấu hình phần cứng tĩnh và điều chỉnh quy mô thủ công  
B. Cấu hình Auto Scaling theo dõi chỉ tiêu CPU Utilization của EC2  
C. Làm nóng trước máy chủ (Pre-warming) kết hợp lập lịch mở rộng  
D. Kiến trúc Serverless với AWS Lambda và Amazon DynamoDB ở chế độ On-demand  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: D**

**Giải thích:**
- Kiến trúc Serverless (Lambda + DynamoDB On-Demand) có khả năng tự động mở rộng quy mô tức thì theo từng mili-giây mà không cần thời gian khởi động máy chủ (warm-up) như EC2.
- Lambda có thể mở rộng lên hàng nghìn phiên bản thực thi đồng thời ngay khi lưu lượng tăng vọt.
- DynamoDB On-Demand tự động điều chỉnh thông lượng tức thì theo số lượng request.
- Auto Scaling của EC2 (phương án B) thường mất từ vài phút để phát hiện tải cao và khởi động máy chủ mới, có thể gây sập hệ thống trong thời gian chờ.
- Serverless là giải pháp đàn hồi và thích ứng tốt nhất cho các biến động tải đột ngột 10x.

**Tài liệu tham khảo:** Serverless Architecture, Elastic Scaling
</details>

---

### Câu Hỏi 17
Một ứng dụng phân phối toàn cầu sử dụng CloudFront, ALB, EC2 và RDS. Người dùng tại một khu vực địa lý cụ thể phàn nàn rằng ứng dụng phản hồi rất chậm. Nguyên nhân có khả năng cao nhất và giải pháp khắc phục là gì?

A. Nâng cấp cấu hình instance EC2 hiện tại lên cỡ lớn hơn  
B. Triển khai thêm một stack ứng dụng tại Region gần người dùng đó và dùng Route 53 định tuyến theo độ trễ (Latency-based routing)  
C. Bật tính năng nén dữ liệu trong CloudFront  
D. Nâng cấp ổ đĩa RDS sang Provisioned IOPS  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- CloudFront chỉ lưu cache các tài nguyên tĩnh; các request động (API, đăng nhập, tìm kiếm) vẫn phải truyền qua đường truyền Internet xuyên lục địa về Region gốc (origin), gây ra độ trễ mạng cao cho người dùng ở xa.
- Triển khai thêm stack ứng dụng tại Region địa phương kết hợp Route 53 Latency Routing giúp đưa cả tầng xử lý động đến gần người dùng nhất.
- Nâng cấp EC2 hay IOPS không giải quyết được bài toán chậm do khoảng cách địa lý và độ trễ đường truyền mạng vật lý.

**Tài liệu tham khảo:** Multi-Region Architecture, Latency Optimization
</details>

---

### Câu Hỏi 18
Một công ty muốn triển khai chiến lược bảo mật phòng thủ theo chiều sâu (Defense-in-Depth) cho ứng dụng web công khai của họ. Tổ hợp các dịch vụ nào sau đây thể hiện đầy đủ nhất kiến trúc này?

A. Chỉ sử dụng Security Groups cho EC2  
B. AWS WAF + AWS Shield + Security Groups + Network ACLs + Mã hóa dữ liệu bằng AWS KMS  
C. Chỉ áp dụng các chính sách phân quyền IAM và Security Groups  
D. Cấu hình CloudFront chỉ chấp nhận kết nối giao thức HTTPS  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Phòng thủ theo chiều sâu (Defense-in-Depth) đòi hỏi phải thiết lập nhiều lớp bảo vệ độc lập từ ngoài vào trong:
  1. Lớp Biên (Edge): AWS WAF (chặn tấn công ứng dụng L7) + AWS Shield (chống DDoS L3/L4).
  2. Lớp Mạng (Network): Network ACLs (tường lửa cấp subnet) + Security Groups (tường lửa cấp máy chủ).
  3. Lớp Dữ Liệu (Data): Mã hóa dữ liệu tĩnh bằng AWS KMS và mã hóa đường truyền bằng TLS.
- Các phương án khác chỉ áp dụng một hoặc hai tầng đơn lẻ, dễ bị vượt qua khi một điểm phòng thủ bị chọc thủng.

**Tài liệu tham khảo:** Defense in Depth, Security Patterns
</details>

---

### Câu Hỏi 19
Một ứng dụng xử lý theo lô cần đọc các thông điệp từ một hàng đợi, xử lý chúng và chỉ xóa thông điệp khỏi hàng đợi sau khi quá trình xử lý đã thành công hoàn toàn. Dịch vụ và cơ chế nào nên được áp dụng?

A. Amazon SNS với cơ chế xóa tức thì sau khi gửi  
B. Amazon SQS với khoảng thời gian ẩn (Visibility Timeout) và lệnh xóa tường minh (Explicit Deletion)  
C. Amazon Kinesis với cơ chế checkpointing  
D. Amazon EventBridge kết hợp AWS Lambda  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Amazon SQS sử dụng cơ chế Visibility Timeout: khi một consumer nhận được message, message đó sẽ tạm thời bị ẩn đi đối với các consumer khác trong khoảng thời gian đã đặt.
- Consumer chỉ gọi lệnh `DeleteMessage` sau khi đã xử lý thành công.
- Nếu consumer gặp sự cố hoặc xử lý thất bại trước khi xóa, khi hết hạn Visibility Timeout, message sẽ tự động xuất hiện trở lại trên hàng đợi để consumer khác tiếp nhận xử lý lại.
- Cơ chế này đảm bảo thông điệp không bao giờ bị mất mát giữa chừng.
- SNS không lưu trữ message bền vững.

**Tài liệu tham khảo:** SQS, Message Processing Patterns
</details>

---

### Câu Hỏi 20
Một công ty muốn tối ưu hóa chi phí cho một môi trường phát triển (development) chỉ hoạt động từ thứ Hai đến thứ Sáu, trong khung giờ từ 9 giờ sáng đến 6 giờ tối. Môi trường này bao gồm các máy chủ EC2, cơ sở dữ liệu RDS và NAT Gateway. Biện pháp nào là HIỆU QUẢ NHẤT?

A. Mua các phiên bản Reserved Instances cam kết 3 năm  
B. Sử dụng AWS Instance Scheduler để tự động bật/tắt các tài nguyên ngoài giờ hành chính  
C. Di chuyển toàn bộ hệ thống sang kiến trúc Serverless  
D. Chuyển tất cả máy chủ sang sử dụng Spot Instances  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Một tuần có 168 giờ, môi trường dev hoạt động 45 giờ (5 ngày x 9 giờ), tức là nhàn rỗi tới ~73% thời gian (ban đêm và cuối tuần).
- Sử dụng AWS Instance Scheduler (hoặc EventBridge + Lambda) để tự động dừng (Stop) EC2 và RDS ngoài giờ làm việc sẽ tiết kiệm ngay lập tức tới gần 70% chi phí điện toán.
- Reserved Instances vẫn tính tiền liên tục 24/7 ngay cả khi không dùng.
- Spot Instances có thể bị gián đoạn bất ngờ giữa giờ làm việc của lập trình viên, gây ảnh hưởng năng suất.
- Di chuyển sang Serverless đòi hỏi phải viết lại toàn bộ mã nguồn ứng dụng, tốn kém chi phí ban đầu.

**Tài liệu tham khảo:** Cost Optimization, Instance Scheduler
</details>

---

## Tóm Tắt Ôn Tập

### Các Khái Niệm Cốt Lõi Đã Kiểm Tra:
1. **Kiến Trúc Serverless**: S3, CloudFront, API Gateway, Lambda, DynamoDB - tự co giãn tức thì, trả tiền theo sử dụng.
2. **Tính Sẵn Sàng Cao (HA)**: Triển khai Multi-AZ, Auto Scaling, Elastic Load Balancing.
3. **Khôi Phục Sau Thảm Họa (DR)**: Bốn nấc thang Backup & Restore, Pilot Light, Warm Standby, Multi-Site Active-Active.
4. **Tách Rời Vi Dịch Vụ**: Tách biệt luồng xử lý bằng SQS (hàng đợi đệm tải), SNS (phát tán pub/sub), EventBridge (định tuyến sự kiện).
5. **Bộ Nhớ Đệm (Caching)**: CloudFront (biên), API Gateway (API), ElastiCache (ứng dụng/DB quan hệ), DAX (chuyên trị DynamoDB).
6. **Kiến Trúc Hướng Sự Kiện**: Điều phối bất đồng bộ, S3 Event Notifications, Step Functions quản lý state machine.
7. **Tối Ưu Chi Phí**: Lựa chọn Spot Instances cho batch, lên lịch tự động tắt máy dev với Instance Scheduler.
8. **An Ninh Phòng Thủ Chiều Sâu**: Kết hợp WAF, Shield, Security Groups, NACLs và KMS.
9. **Kiến Trúc Web 3 Tầng**: Phân lập Public Subnet cho Load Balancer, Private Subnets cho Application và Database.
10. **Kiến Trúc Toàn Cầu**: Triển khai Multi-Region kết hợp Route 53 Latency-based Routing và DynamoDB Global Tables.

### Mẹo Thi Cần Nhớ:
- ✅ Multi-AZ để chống sập trung tâm dữ liệu trong một Region; Multi-Region để chống thảm họa diện rộng hoặc phục vụ người dùng toàn cầu.
- ✅ Serverless là đáp án hàng đầu khi đề bài nhấn mạnh *"least operational overhead"* hoặc *"spiky/unpredictable traffic"*.
- ✅ Đặt hàng đợi SQS ở giữa các tầng để chống nghẽn và ngăn chặn mất mát dữ liệu khi tải tăng đột biến.
- ✅ Áp dụng nhiều lớp Caching (CloudFront → ElastiCache → DAX) để tối ưu độ trễ phản hồi và bảo vệ database.
- ✅ Spot Instances giúp tiết kiệm tới 90% chi phí cho các batch job có thể chịu lỗi hoặc resume được.
- ✅ Chiến lược Pilot Light cân bằng hoàn hảo giữa chi phí hợp lý và chỉ tiêu RPO/RTO vừa phải.
- ✅ Không bao giờ đặt máy chủ ứng dụng hoặc cơ sở dữ liệu vào Public Subnet.
