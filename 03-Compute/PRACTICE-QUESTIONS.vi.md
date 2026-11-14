# Compute Services - Bộ Câu Hỏi Ôn Luyện (Practice Questions)

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi tự biên soạn** phục vụ mục đích học tập và ôn thi dựa trên tài liệu chính thức của AWS. Đây **KHÔNG PHẢI là đề thi lộ (exam dumps)** từ kỳ thi chứng chỉ chính thức của AWS.

## Bộ câu hỏi chuẩn format thi SAA-C03

---

### Câu hỏi 1
Một công ty cần chạy tác vụ xử lý dữ liệu hàng loạt (batch processing). Công việc này có thể chịu được việc bị gián đoạn giữa chừng và mục tiêu hàng đầu là giảm thiểu tối đa chi phí. Mô hình tính giá EC2 nào sau đây nên được chọn?

A. On-Demand Instances  
B. Reserved Instances  
C. Spot Instances  
D. Dedicated Hosts  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **Spot Instances** mang lại mức chiết khấu cao nhất (lên tới 90% so với giá On-Demand).
- AWS có quyền thu hồi máy ảo bất cứ lúc nào với thông báo trước 2 phút khi họ cần lại công suất máy chủ.
- Đây là giải pháp hoàn hảo cho các khối lượng công việc chịu lỗi được (fault-tolerant), xử lý hàng loạt, render đồ họa, pipeline CI/CD.
- On-Demand và Dedicated Hosts đắt hơn nhiều. Reserved Instances đòi hỏi phải cam kết 1 đến 3 năm.

**Tài liệu tham khảo:** EC2 Pricing Models, Spot Instances
</details>

---

### Câu hỏi 2
Một ứng dụng web ghi nhận lượng truy cập luôn tăng vọt có thể dự đoán trước vào đúng 9h sáng thứ Hai hàng tuần. Phương thức Auto Scaling nào sau đây mang lại HIỆU QUẢ CHI PHÍ CAO NHẤT?

A. Target Tracking Scaling  
B. Simple Scaling  
C. Step Scaling  
D. Scheduled Scaling  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: D**

**Giải thích:**
- **Scheduled Scaling (Co giãn theo lịch trình)** cho phép bạn chủ động tăng số lượng máy ảo lên trước giờ cao điểm đã biết trước (chủ động - proactive).
- Các hình thức Target Tracking, Step hay Simple scaling đều mang tính phản ứng (reactive), nghĩa là lưu lượng tăng lên làm CPU chạm ngưỡng cảnh báo thì máy ảo mới bắt đầu khởi động, dễ gây nghẽn mạng trong vài phút đầu giờ cao điểm.

**Tài liệu tham khảo:** Auto Scaling Policies, Scheduled Scaling
</details>

---

### Câu hỏi 3
Một ứng dụng web yêu cầu tính sẵn sàng cao trên nhiều Availability Zones (Multi-AZ) và tự động phân phối lưu lượng truy cập. Bộ cân bằng tải nào nên được sử dụng cho lưu lượng HTTP/HTTPS đòi hỏi khả năng định tuyến nâng cao?

A. Classic Load Balancer (CLB)  
B. Application Load Balancer (ALB)  
C. Network Load Balancer (NLB)  
D. Gateway Load Balancer (GWLB)  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **Application Load Balancer (ALB)** hoạt động tại Tầng 7 (Ứng dụng).
- Hỗ trợ các quy tắc định tuyến nâng cao: theo đường dẫn URL (`path-based`), theo tên miền máy chủ (`host-based`), theo HTTP headers, query string và hỗ trợ WebSockets, HTTP/2.
- NLB hoạt động ở Tầng 4 không có các tính năng định tuyến URL này.

**Tài liệu tham khảo:** Application Load Balancer, ELB Types
</details>

---

### Câu hỏi 4
Một ứng dụng kiến trúc Microservices cần một bộ cân bằng tải có khả năng xử lý hàng triệu yêu cầu mỗi giây với độ trễ siêu thấp và bắt buộc phải cung cấp địa chỉ IP tĩnh cố định (Static IP). Bộ cân bằng tải nào nên được sử dụng?

A. Application Load Balancer (ALB)  
B. Network Load Balancer (NLB)  
C. Classic Load Balancer (CLB)  
D. Amazon CloudFront  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **Network Load Balancer (NLB)** hoạt động ở Tầng 4 (TCP/UDP/TLS).
- Có khả năng xử lý hàng triệu request/giây với độ trễ cực thấp (micro-seconds).
- **Cung cấp sẵn Elastic IP tĩnh** cho mỗi Availability Zone (rất quan trọng khi đối tác cần whitelist IP trên Firewall của họ). ALB không cung cấp IP tĩnh mà chỉ cung cấp tên miền DNS.

**Tài liệu tham khảo:** Network Load Balancer, Layer 4 vs Layer 7
</details>

---

### Câu hỏi 5
Một doanh nghiệp muốn chạy các đoạn mã lập trình phản hồi lại các sự kiện (events) mà không muốn phải quản trị máy chủ, hệ điều hành hay bất kỳ hạ tầng nào. Mã nguồn chỉ thực thi khi được kích hoạt và tự động mở rộng quy mô. Dịch vụ nào nên được lựa chọn?

A. Amazon EC2 kết hợp Auto Scaling  
B. AWS Lambda  
C. Amazon ECS  
D. AWS Elastic Beanstalk  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Lambda** là dịch vụ điện toán không máy chủ (Serverless Compute) theo mô hình hướng sự kiện (event-driven).
- Bạn chỉ cần tải code lên; Lambda sẽ tự động khởi chạy và co giãn từ 1 đến hàng ngàn request đồng thời, chỉ tính tiền khi code thực tế chạy tính theo mili-giây.

**Tài liệu tham khảo:** AWS Lambda, Serverless Computing
</details>

---

### Câu hỏi 6
Một ứng dụng chạy trên cụm EC2 có lượng truy cập biến động liên tục và quản trị viên muốn duy trì mức sử dụng CPU trung bình của cụm ở mức 50%. Chính sách Auto Scaling nào nên được cấu hình?

A. Simple Scaling  
B. Step Scaling  
C. Target Tracking Scaling  
D. Predictive Scaling  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **Target Tracking Scaling** hoạt động tương tự như bộ điều hòa nhiệt độ: Bạn chỉ cần đặt một giá trị mục tiêu (ví dụ: CPU = 50%), Auto Scaling sẽ tự động tính toán tăng hoặc giảm số lượng máy ảo để duy trì chỉ số đó ổn định. Đây là cách tiếp cận đơn giản và hiệu quả nhất.

**Tài liệu tham khảo:** Target Tracking Scaling, Auto Scaling Policies
</details>

---

### Câu hỏi 7
Một công ty muốn triển khai các ứng dụng đóng gói Docker Containers nhưng muốn tránh hoàn toàn việc phải quản lý, cấu hình và vá lỗi các máy ảo EC2 nền tảng. Dịch vụ nào sau đây đáp ứng được yêu cầu này?

A. Amazon ECS với EC2 Launch Type  
B. Amazon ECS với Fargate Launch Type  
C. Amazon EKS với Self-managed Nodes  
D. AWS Elastic Beanstalk  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Fargate** là công cụ Serverless Compute dành cho Containers (hỗ trợ cả ECS và EKS).
- Khi dùng Fargate, bạn không cần phải tạo cụm EC2, không cần vá OS, không cần quản lý kích thước máy ảo. Bạn chỉ cần định nghĩa lượng CPU và RAM cho từng Container Task.

**Tài liệu tham khảo:** AWS Fargate, Amazon ECS
</details>

---

### Câu hỏi 8
Một cụm máy ảo EC2 phục vụ tính toán hiệu năng cao (HPC) cần kết nối mạng với nhau với độ trễ thấp nhất có thể và băng thông thông lượng tối đa. Nhóm vị trí máy ảo (Placement Group) nào nên được sử dụng?

A. Cluster Placement Group  
B. Spread Placement Group  
C. Partition Placement Group  
D. Không cần dùng Placement Group  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **Cluster Placement Group** gom tất cả các máy ảo vào chung một vị trí vật lý (cùng một tủ Rack) trong **duy nhất một Availability Zone**.
- Thiết kế này mang lại tốc độ mạng lên tới 10–100 Gbps giữa các máy và độ trễ cực thấp (sub-millisecond), lý tưởng cho HPC và tính toán dữ liệu lớn.

**Tài liệu tham khảo:** EC2 Placement Groups
</details>

---

### Câu hỏi 9
Một nhóm phát triển muốn triển khai một ứng dụng web hoàn chỉnh có đầy đủ tính năng tự động co giãn (Auto Scaling), cân bằng tải (Load Balancing) và giám sát sức khỏe mà không muốn tốn thời gian thiết kế hạ tầng thủ công. Dịch vụ nào nên được lựa chọn?

A. AWS Lambda  
B. Amazon EC2 kết hợp Auto Scaling thủ công  
C. AWS Elastic Beanstalk  
D. Amazon Lightsail  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **AWS Elastic Beanstalk** là nền tảng PaaS của AWS. Lập trình viên chỉ cần upload file mã nguồn (Java, Python, Node.js, Docker...), Beanstalk sẽ tự động tạo và kết nối EC2, Auto Scaling, Load Balancer, CloudWatch và chứng chỉ SSL một cách hoàn chỉnh.

**Tài liệu tham khảo:** AWS Elastic Beanstalk, PaaS
</details>

---

### Câu hỏi 10
Một ứng dụng yêu cầu cam kết chắc chắn có sẵn máy ảo EC2 tại một Availability Zone cụ thể trong mùa mua sắm cao điểm (Black Friday) nhưng công ty không muốn cam kết dài hạn từ 1 đến 3 năm. Phương án nào đáp ứng được?

A. Reserved Instances  
B. Savings Plans  
C. On-Demand Capacity Reservations  
D. Spot Instances  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **On-Demand Capacity Reservations** cho phép bạn giữ chỗ trước công suất phần cứng tại một AZ cụ thể mà không cần cam kết thời hạn 1–3 năm (bạn có thể hủy bất kỳ lúc nào). Bạn trả giá theo mức On-Demand cho khoảng thời gian giữ chỗ đó.

**Tài liệu tham khảo:** On-Demand Capacity Reservations
</details>

---

### Câu hỏi 11
Một hàm AWS Lambda thường xuyên bị báo lỗi Timeout sau 3 giây khi xử lý các file dữ liệu dung lượng lớn. Cần điều chỉnh thông số cấu hình nào?

A. Tăng lượng bộ nhớ RAM của Lambda  
B. Tăng thời gian Timeout trong cấu hình hàm Lambda  
C. Sử dụng Lambda Layers  
D. Chuyển đổi bắt buộc sang EC2  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Thời gian Timeout mặc định của Lambda khi mới tạo là 3 giây.
- Bạn hoàn toàn có thể tăng giới hạn này lên tối đa **15 phút (900 giây)** trong phần cấu hình Function Settings.

**Tài liệu tham khảo:** Lambda Configuration, Lambda Limits
</details>

---

### Câu hỏi 12
Một ngân hàng yêu cầu các máy chủ EC2 phải chạy trên phần cứng vật lý hoàn toàn dành riêng cho họ để đáp ứng quy định tuân thủ tài chính nghiêm ngặt, đồng thời muốn sử dụng lại giấy phép bản quyền phần mềm có sẵn của họ (BYOL). Tùy chọn nào phù hợp nhất?

A. Dedicated Instances  
B. Dedicated Hosts  
C. Reserved Instances  
D. Spot Instances  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **EC2 Dedicated Hosts** cung cấp toàn bộ một máy chủ vật lý chuyên dụng cho riêng bạn, cho phép bạn nhìn thấy rõ cấu trúc sockets, cores và quản lý việc mang giấy phép bản quyền phần mềm từ On-Premises lên đám mây (BYOL - Bring Your Own License).

**Tài liệu tham khảo:** Dedicated Hosts, Dedicated Instances, BYOL
</details>

---

### Câu hỏi 13
Một Auto Scaling Group đang duy trì 10 instances (Desired Capacity = 10). Một kỹ sư vô tình bấm Terminate (xóa) 3 máy ảo trực tiếp trên console. Điều gì sẽ xảy ra tiếp theo?

A. Auto Scaling Group xóa tiếp 3 máy ảo nữa  
B. Auto Scaling Group tự động khởi chạy 3 máy ảo mới để bù lại số lượng  
C. Auto Scaling Group không làm gì cả  
D. Hệ thống chỉ gửi email cảnh báo mà không can thiệp  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Mục tiêu sống còn của Auto Scaling Group là duy trì số lượng máy ảo bằng với chỉ số **Desired Capacity**. Khi phát hiện số máy chạy thực tế tụt xuống còn 7, ASG sẽ tự động kích hoạt tiến trình Scale-out để tạo thêm 3 máy ảo mới nhằm đạt lại mốc 10.

**Tài liệu tham khảo:** Auto Scaling Groups, Desired Capacity
</details>

---

### Câu hỏi 14
Một hệ thống xử lý phân tán cần điều phối nhiều hàm Lambda thực thi tuần tự và song song, có khả năng bắt lỗi, thử lại tự động (retry) và theo dõi trạng thái luồng nghiệp vụ. Dịch vụ nào nên được lựa chọn?

A. Amazon SQS  
B. Amazon SNS  
C. AWS Step Functions  
D. Amazon EventBridge  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **AWS Step Functions** là dịch vụ điều phối luồng quy trình Serverless dạng máy trạng thái (State Machine). Nó cho phép trực quan hóa luồng gọi các hàm Lambda, xử lý ngoại lệ `Catch`, tự động `Retry` khi có lỗi và hỗ trợ các tác vụ chạy song song hoặc phân nhánh `Choice`.

**Tài liệu tham khảo:** AWS Step Functions, Serverless Orchestration
</details>

---

### Câu hỏi 15
Một ứng dụng web thông thường có mức tiêu thụ CPU cơ bản thấp nhưng thỉnh thoảng cần bùng nổ năng lực xử lý đột biến trong thời gian ngắn mà vẫn đảm bảo tiết kiệm chi phí tối đa. Dòng máy ảo EC2 nào là phù hợp nhất?

A. M5 (General Purpose)  
B. C5 (Compute Optimized)  
C. T3 (Burstable Performance)  
D. R5 (Memory Optimized)  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **Dòng T3/T4g (Burstable Performance)** hoạt động theo cơ chế tích lũy tín chỉ CPU (CPU Credits). Khi tải thấp, máy tích lũy tín chỉ; khi có traffic đột biến, máy tiêu dùng tín chỉ để bùng nổ lên 100% năng lực CPU mà không phải trả tiền thuê máy ảo loại đắt đỏ.

**Tài liệu tham khảo:** T3 Instances, Burstable Performance, CPU Credits
</details>

---

### Câu hỏi 16
Một doanh nghiệp muốn triển khai các ứng dụng Kubernetes container nhưng muốn AWS đảm nhận toàn bộ việc quản lý, nâng cấp và sao lưu cụm Control Plane (Master nodes). Dịch vụ nào nên được lựa chọn?

A. Amazon ECS  
B. Amazon EKS  
C. AWS Fargate  
D. AWS Elastic Beanstalk  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon EKS (Elastic Kubernetes Service)** là dịch vụ Kubernetes được quản lý chuẩn quốc tế. AWS sẽ quản lý cụm Control Plane trên nhiều AZ đảm bảo độ sẵn sàng 99.95%, giúp bạn chỉ cần tập trung vận hành các Worker Nodes và Pods.

**Tài liệu tham khảo:** Amazon EKS, Kubernetes on AWS
</details>

---

### Câu hỏi 17
Một Auto Scaling Group cần đảm bảo rằng các máy ảo EC2 mới khởi chạy có đủ thời gian để nạp ứng dụng và sẵn sàng nhận traffic trước khi Auto Scaling bắt đầu kiểm tra sức khỏe và có thể coi nó là unhealthy. Thông số nào cần được cấu hình?

A. EC2 Status Checks  
B. ELB Health Checks  
C. Health Check Grace Period  
D. CloudWatch Alarms  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **Health Check Grace Period (Thời gian ân hạn)**: Là khoảng thời gian chờ (mặc định 300 giây) mà Auto Scaling sẽ bỏ qua kết quả kiểm tra sức khỏe của máy ảo mới khởi chạy, giúp máy có đủ thời gian boot OS và nạp ứng dụng web trước khi bị đánh dấu là lỗi.

**Tài liệu tham khảo:** Auto Scaling Health Checks, Grace Period
</details>

---

### Câu hỏi 18
Một công ty muốn di chuyển ứng dụng Windows Server nội bộ lên AWS theo chiến lược "Lift-and-Shift" (chuyển nguyên trạng) mà không cần phải viết lại mã nguồn hay đóng gói container. Lựa chọn điện toán nào là PHÙ HỢP NHẤT?

A. AWS Lambda  
B. Amazon ECS  
C. Amazon EC2  
D. AWS Fargate  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **Amazon EC2** là lựa chọn số 1 cho chiến lược di chuyển Rehost (Lift-and-Shift). Bạn chỉ cần khởi chạy máy ảo EC2 chạy hệ điều hành Windows Server tương đương và chuyển ứng dụng sang chạy nguyên trạng mà không tốn công tái cấu trúc phần mềm.

**Tài liệu tham khảo:** Migration Strategies, EC2 for Windows
</details>

---

### Câu hỏi 19
Một hàm AWS Lambda được kích hoạt khi có file tải lên S3. Vào giờ cao điểm, có hàng ngàn file được upload cùng lúc. Dịch vụ Lambda sẽ xử lý tình huống này ra sao theo mặc định?

A. Bắt buộc phải tăng RAM của Lambda  
B. Bắt buộc phải bật Reserved Concurrency trước  
C. Lambda tự động mở rộng quy mô đồng thời (scale concurrently) để xử lý  
D. Bắt buộc phải dùng Step Functions  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- AWS Lambda được thiết kế để tự động co giãn thực thi đồng thời theo số lượng sự kiện gửi đến, miễn là nằm trong giới hạn hạn ngạch đồng thời của tài khoản (mặc định 1.000 concurrent executions).

**Tài liệu tham khảo:** Lambda Concurrency, Automatic Scaling
</details>

---

### Câu hỏi 20
Một ứng dụng web thương mại điện tử cần duy trì phiên đăng nhập của người dùng (Session State) khi chạy trên cụm EC2 đứng sau Application Load Balancer. Đâu là giải pháp thiết kế kiến trúc TỐI ƯU NHẤT theo khuyến nghị của AWS?

A. Lưu dữ liệu session trên ổ đĩa cục bộ của từng máy ảo EC2  
B. Bật tính năng Sticky Sessions trên ALB  
C. Lưu trữ dữ liệu session tập trung trên Amazon ElastiCache hoặc Amazon DynamoDB  
D. Thay thế ALB bằng Network Load Balancer (NLB)  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- Đây là nguyên tắc thiết kế **Kiến trúc phi trạng thái (Stateless Architecture)** cốt lõi trong đề thi AWS. Bằng cách lưu session tập trung vào **ElastiCache (Redis/Memcached)** hoặc **DynamoDB**, mọi máy ảo EC2 đều có thể phục vụ request của bất kỳ người dùng nào, và việc một máy ảo bị hỏng hay tự động co giãn (Auto Scaling) sẽ không làm mất phiên đăng nhập của khách hàng.

**Tài liệu tham khảo:** Stateless Architecture, Session Management, ElastiCache
</details>

---

### Câu hỏi 21
Một doanh nghiệp cần chạy các dịch vụ AWS trực tiếp trong chính trung tâm dữ liệu riêng của họ (On-Premises) để đáp ứng quy định khắt khe về nơi cư trú dữ liệu, nhưng vẫn muốn quản lý hạ tầng theo cùng một mô hình và giao diện đồng nhất như trên AWS Cloud. Dịch vụ nào nên được sử dụng?

A. AWS Outposts  
B. Amazon EC2 Dedicated Hosts  
C. AWS Snowball Edge  
D. AWS Direct Connect  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Outposts** là giải pháp phần cứng do AWS lắp đặt trực tiếp vào trung tâm dữ liệu của khách hàng, mang toàn bộ các dịch vụ AWS (EC2, EBS, S3, RDS, ECS...) về chạy tại chỗ trong mạng On-Premises.

**Tài liệu tham khảo:** AWS Outposts, Hybrid Cloud
</details>

---

### Câu hỏi 22
Một viện nghiên cứu khoa học cần chạy các tác vụ tính toán xử lý hàng loạt quy mô lớn (High-Throughput Batch Computing) trên AWS với khả năng tự động lập lịch công việc và tự động cấp phát tài nguyên tính toán (EC2/Spot). Dịch vụ nào nên được lựa chọn?

A. AWS Batch  
B. Amazon EC2 Auto Scaling  
C. AWS Lambda  
D. Amazon EMR  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Batch** là dịch vụ chuyên biệt được tối ưu hóa cho các tác vụ xử lý hàng loạt quy mô lớn, tự động phân tích hàng đợi công việc, lựa chọn số lượng máy ảo EC2/Spot/Fargate tối ưu để thực thi rồi tự giải phóng tài nguyên khi hoàn tất.

**Tài liệu tham khảo:** AWS Batch, Batch Computing
</details>

---

### Câu hỏi 23
Một nhóm phát triển muốn tìm kiếm, chia sẻ và triển khai nhanh các ứng dụng Serverless mẫu do cộng đồng và AWS phát hành. Dịch vụ nào nên được sử dụng?

A. AWS Serverless Application Repository (SAR)  
B. AWS Marketplace  
C. AWS Lambda Layers  
D. AWS CloudFormation StackSets  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Serverless Application Repository (SAR)** là kho lưu trữ chuyên biệt dành riêng cho các ứng dụng Serverless đóng gói sẵn theo chuẩn AWS SAM.

**Tài liệu tham khảo:** AWS Serverless Application Repository, Serverless Deployment
</details>

---

### Câu hỏi 24
Một doanh nghiệp muốn chạy các máy ảo VMware vSphere trên AWS một cách liền mạch và tiếp tục sử dụng các công cụ quản trị VMware quen thuộc (vCenter). Giải pháp nào nên được lựa chọn?

A. VMware Cloud on AWS  
B. AWS Outposts  
C. Amazon EC2 Dedicated Hosts  
D. AWS Snowball Edge  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **VMware Cloud on AWS** là giải pháp hợp tác chiến lược giữa VMware và AWS, cho phép triển khai môi trường Software-Defined Data Center (SDDC) của VMware trực tiếp trên nền tảng hạ tầng bare-metal của AWS.

**Tài liệu tham khảo:** VMware Cloud on AWS, Hybrid VMware
</details>

---

### Câu hỏi 25
Một doanh nghiệp toàn cầu cần triển khai các dịch vụ tính toán và lưu trữ đặt ngay tại các trạm biên mạng di động viễn thông 5G để phục vụ các ứng dụng di động đòi hỏi độ trễ siêu thấp (< 10ms). Dịch vụ AWS nào phù hợp nhất?

A. AWS Wavelength  
B. AWS Outposts  
C. Amazon CloudFront  
D. AWS Direct Connect  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Wavelength** nhúng hạ tầng AWS trực tiếp vào trung tâm dữ liệu của các nhà mạng viễn thông 5G để phục vụ các thiết bị di động với độ trễ một chữ số mili-giây.

**Tài liệu tham khảo:** AWS Wavelength, Edge Computing
</details>

---

### Câu hỏi 26
Một công ty muốn quản lý và điều phối các cụm ứng dụng container chạy trên chính hạ tầng máy chủ vật lý riêng của họ nhưng sử dụng cùng giao diện bảng điều khiển của Amazon ECS hoặc EKS. Cặp dịch vụ nào sau đây hỗ trợ mô hình này?

A. Amazon ECS Anywhere và Amazon EKS Anywhere  
B. AWS Outposts  
C. AWS Fargate  
D. Amazon EC2 Dedicated Hosts  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **ECS Anywhere** và **EKS Anywhere** cho phép bạn cài đặt agent lên các máy chủ on-premises của riêng bạn và quản trị tập trung tất cả các container đó từ bảng điều khiển AWS Console trên đám mây.

**Tài liệu tham khảo:** ECS Anywhere, EKS Anywhere, Hybrid Containers
</details>

---

### Câu hỏi 27
Một ứng dụng cần một dịch vụ cơ sở dữ liệu NoSQL tương thích hoàn toàn với mã nguồn mở Apache Cassandra nhưng được AWS quản lý toàn diện (Managed Service), tự động co giãn và thanh toán theo dung lượng sử dụng. Dịch vụ nào nên được chọn?

A. Amazon Keyspaces (for Apache Cassandra)  
B. Amazon DynamoDB  
C. Amazon RDS for PostgreSQL  
D. Amazon Aurora  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **Amazon Keyspaces** là dịch vụ cơ sở dữ liệu tương thích Apache Cassandra được quản lý hoàn toàn, hỗ trợ ngôn ngữ truy vấn CQL quen thuộc.

**Tài liệu tham khảo:** Amazon Keyspaces, Managed Cassandra
</details>

---

### Câu hỏi 28
Một tổ chức tài chính cần một dịch vụ cơ sở dữ liệu sổ cái (Ledger Database) được quản lý toàn diện, có tính chất bất biến (immutable) và có thể xác minh bằng mật mã học (cryptographically verifiable) để theo dõi toàn bộ lịch sử thay đổi của các giao dịch tiền tệ. Dịch vụ nào nên được lựa chọn?

A. Amazon QLDB (Quantum Ledger Database)  
B. Amazon Aurora  
C. Amazon RDS  
D. Amazon DynamoDB  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **Amazon QLDB** là cơ sở dữ liệu sổ cái chuyên dụng, cung cấp nhật ký giao dịch minh bạch, bất biến và sử dụng thuật toán băm mã hóa mật mã học (SHA-256 cryptographic hash) để chứng minh dữ liệu không bị ai can thiệp sửa đổi.

**Tài liệu tham khảo:** Amazon QLDB, Ledger Database
</details>
