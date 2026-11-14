# Dịch vụ Mạng (Networking) - Câu hỏi luyện tập (Practice Questions)

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi luyện tập nguyên bản** được biên soạn cho mục đích học tập dựa trên tài liệu chính thức của AWS. Đây **KHÔNG PHẢI là đề thi thật** trích xuất từ kỳ thi chứng chỉ AWS.

## Câu hỏi Chuẩn Đề thi (SAA-C03)

---

### Câu hỏi 1
Một công ty muốn tạo một mạng lưới cô lập, bảo mật trên AWS để triển khai các tài nguyên đám mây của họ. Họ nên sử dụng dịch vụ AWS nào?

A. AWS Direct Connect  
B. Amazon VPC  
C. AWS Transit Gateway  
D. Amazon Route 53  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon VPC (Virtual Private Cloud)** cung cấp môi trường mạng ảo được cô lập logic trên AWS Cloud.
- Khách hàng có toàn quyền kiểm soát cấu hình mạng: dải IP CIDR, chia subnet, bảng định tuyến (route tables), cổng kết nối (gateways) và các tầng bảo mật.
- Cho phép phân tách linh hoạt thành Public Subnets và Private Subnets.

**Các thành phần cốt lõi của VPC**:
- **CIDR Block**: Dải địa chỉ IP (ví dụ: `10.0.0.0/16`)
- **Subnets**: Phân đoạn mạng con gắn với từng AZ
- **Route Tables**: Kiểm soát hướng đi của lưu lượng mạng
- **Internet Gateway (IGW)**: Cho phép kết nối 2 chiều ra Internet
- **NAT Gateway**: Cấp quyền kết nối Internet chiều ra (outbound) cho private subnet

**Tài liệu tham khảo:** Amazon VPC, VPC Fundamentals
</details>

---

### Câu hỏi 2
Một private subnet chứa các EC2 instance cần tải các bản cập nhật phần mềm (software patches) từ Internet. Các instance này TUYỆT ĐỐI KHÔNG ĐƯỢC phép nhận kết nối trực tiếp từ Internet vào. Cần phải cấu hình thành phần nào?

A. Internet Gateway  
B. NAT Gateway  
C. Virtual Private Gateway  
D. VPC Peering  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **NAT Gateway (Network Address Translation)** cho phép các instance trong private subnet kết nối ra ngoài Internet (chiều đi - outbound) nhưng ngăn chặn toàn bộ các kết nối từ ngoài Internet chủ động truy cập vào instance (chiều đến - inbound).
- NAT Gateway bắt buộc phải được triển khai trong một **Public Subnet** (có Elastic IP và có route trỏ ra IGW).
- Cập nhật Route Table của Private Subnet trỏ `0.0.0.0/0` tới NAT Gateway.

**So sánh NAT Gateway vs NAT Instance**:

| Tiêu chí | NAT Gateway | NAT Instance |
|---|---|---|
| **Mức độ quản lý** | AWS quản lý toàn diện | Người dùng tự quản lý trên EC2 |
| **Độ sẵn sàng (HA)** | Tích hợp sẵn HA trong AZ | Phải tự cấu hình kịch bản failover |
| **Băng thông** | Tự động mở rộng lên tới 45 - 100 Gbps | Bị giới hạn bởi kích thước máy ảo EC2 |
| **Bảo trì** | AWS tự động vá lỗi phần mềm | Người dùng tự chịu trách nhiệm vá OS/phần mềm |

**Tài liệu tham khảo:** NAT Gateway, Private Subnet Internet Access
</details>

---

### Câu hỏi 3
Một công ty sở hữu một VPC với dải mạng CIDR `10.0.0.0/16`. Họ muốn chia nhỏ thành các subnet. Có bao nhiêu địa chỉ IP khả dụng cho người dùng trong một subnet `/24`?

A. 128  
B. 256  
C. 251  
D. 254  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Một subnet `/24` có tổng cộng 256 địa chỉ IP ($2^{(32-24)} = 2^8 = 256$).
- **AWS luôn bảo lưu 5 địa chỉ IP** trong mỗi subnet:
  - `.0`: Network address (Địa chỉ mạng)
  - `.1`: AWS VPC Router
  - `.2`: DNS Resolver (AmazonProvidedDNS)
  - `.3`: AWS bảo lưu dự phòng tương lai
  - `.255`: Broadcast address (AWS không dùng broadcast nhưng vẫn bảo lưu)
- Số IP người dùng có thể sử dụng: $256 - 5 = \mathbf{251}$ địa chỉ IP.

**Bảng tính nhanh kích thước CIDR**:
- `/16`: 65,536 IPs tổng $\rightarrow$ 65,531 IPs khả dụng
- `/24`: 256 IPs tổng $\rightarrow$ 251 IPs khả dụng
- `/28`: 16 IPs tổng $\rightarrow$ 11 IPs khả dụng

**Tài liệu tham khảo:** VPC CIDR, Subnet Sizing
</details>

---

### Câu hỏi 4
Một ứng dụng chạy trong VPC cần kết nối tới các dịch vụ AWS (như Amazon S3, Amazon DynamoDB) mà lưu lượng dữ liệu không được phép đi qua mạng Internet công cộng. Cần cấu hình giải pháp nào?

A. NAT Gateway  
B. Internet Gateway  
C. VPC Endpoint  
D. VPN Connection  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **VPC Endpoints** cho phép thiết lập kết nối riêng tư giữa VPC của bạn và các dịch vụ AWS được hỗ trợ mà không cần Internet Gateway, NAT Gateway hay VPN.
- Toàn bộ lưu lượng truyền tải hoàn toàn nằm trong hạ tầng mạng nội bộ của AWS.

**Phân loại VPC Endpoint**:

| Loại Endpoint | Dịch vụ hỗ trợ | Cơ chế triển khai | Chi phí |
|---|---|---|---|
| **Gateway Endpoint** | **Amazon S3, DynamoDB** | Khai báo đích đến trong Route Table | **Hoàn toàn MIỄN PHÍ** |
| **Interface Endpoint** | Hầu hết các dịch vụ AWS khác | Tạo card mạng ENI gắn IP nội bộ | Tính phí theo giờ + dung lượng data |

**Tài liệu tham khảo:** VPC Endpoints, Private Connectivity
</details>

---

### Câu hỏi 5
Một doanh nghiệp muốn kết nối trung tâm dữ liệu on-premises của họ với AWS bằng một đường truyền vật lý riêng biệt, chuyên dụng và không đi qua Internet công cộng. Họ nên sử dụng dịch vụ nào?

A. AWS VPN  
B. AWS Direct Connect  
C. Internet Gateway  
D. VPC Peering  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Direct Connect (DX)** cung cấp đường truyền cáp vật lý riêng biệt nối thẳng từ mạng on-premises tới AWS qua đối tác Direct Connect Location.
- Bỏ qua hoàn toàn mạng Internet công cộng, đem lại độ trễ mạng cực kỳ ổn định, băng thông lớn và giảm chi phí truyền dữ liệu ra ngoài (Data Transfer Out).

**So sánh Direct Connect vs Site-to-Site VPN**:

| Đặc điểm | Direct Connect | Site-to-Site VPN |
|---|---|---|
| **Đường truyền** | Cáp quang vật lý riêng biệt | Đi qua mạng Internet công cộng |
| **Băng thông** | Từ 1 Gbps đến 100 Gbps | Tối đa 1.25 Gbps trên mỗi tunnel |
| **Độ trễ** | Rất thấp và cực kỳ ổn định | Biến thiên phụ thuộc đường truyền Internet |
| **Mã hóa** | Mặc định không mã hóa (có thể cấu hình IPsec/MACsec) | Mã hóa IPsec mặc định |
| **Thời gian triển khai** | Vài tuần đến vài tháng | Vài phút đến vài giờ |

**Tài liệu tham khảo:** AWS Direct Connect, Hybrid Connectivity
</details>

---

### Câu hỏi 6
Một công ty cần định tuyến kết nối giữa hàng chục VPC phân tán trên nhiều AWS Account khác nhau theo cách có khả năng mở rộng tốt nhất. Giải pháp nào là TỐI ƯU NHẤT?

A. Thiết lập kết nối VPC Peering giữa tất cả các cặp VPC  
B. Sử dụng AWS Transit Gateway  
C. Thiết lập nhiều kết nối VPN  
D. Dùng Internet Gateway  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Transit Gateway** đóng vai trò là một Router đám mây tập trung kết nối các VPC và mạng on-premises theo mô hình **Hub-and-Spoke**.
- Hỗ trợ định tuyến có tính chất bắc cầu (transitive routing) và có thể kết nối lên đến 5,000 VPC.
- Nếu dùng **VPC Peering**, do không có tính bắc cầu, kết nối $N$ VPC đòi hỏi phải tạo $N \times (N-1) / 2$ kết nối mạng lưới (Full Mesh), rất phức tạp và khó quản lý khi mở rộng.

**Tài liệu tham khảo:** AWS Transit Gateway, VPC Connectivity
</details>

---

### Câu hỏi 7
Một ứng dụng trong VPC cần phân giải tên miền DNS. Máy chủ DNS trong VPC nên được cấu hình tại địa chỉ nào?

A. Máy chủ DNS tùy biến triển khai trên EC2  
B. Sử dụng AWS-provided DNS tại địa chỉ `.2` của dải mạng VPC  
C. Sử dụng Route 53 Resolver  
D. Cả B và C đều đúng  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: D**

**Giải thích:**
- Trong mỗi VPC của AWS, dịch vụ DNS mặc định (Route 53 Resolver / AmazonProvidedDNS) luôn nằm tại địa chỉ IP cơ sở của VPC cộng thêm 2 (ví dụ VPC `10.0.0.0/16` thì DNS nằm tại `10.0.0.2` hoặc địa chỉ reserved `169.254.169.253`).
- **Route 53 Resolver** cho phép mở rộng khả năng phân giải tên miền lai (Hybrid DNS) giữa on-premises và AWS thông qua Inbound/Outbound Endpoints.
- Do đó cả B và C đều là cơ chế phân giải DNS chính thống của AWS trong VPC.

**Tài liệu tham khảo:** VPC DNS, Route 53 Resolver
</details>

---

### Câu hỏi 8
Một công ty muốn bảo vệ ứng dụng web khỏi các cuộc tấn công từ chối dịch vụ (DDoS) và lọc các luồng traffic độc hại chứa mã độc (như SQL Injection, XSS). Nên sử dụng cặp dịch vụ AWS nào? (Chọn HAI đáp án)

A. AWS WAF  
B. AWS Shield  
C. Security Groups  
D. AWS GuardDuty  
E. Network ACLs  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A, B**

**Giải thích:**
- **AWS Shield**: Dịch vụ chuyên dụng chống tấn công DDoS tại tầng mạng (Layer 3/4) và ứng dụng (Layer 7). Bản Standard được kích hoạt tự động miễn phí; bản Advanced cung cấp tính năng bảo vệ nâng cao và hỗ trợ 24/7 từ đội ngũ ứng cứu sự cố SRT.
- **AWS WAF (Web Application Firewall)**: Tường lửa ứng dụng web hoạt động ở tầng 7 (HTTP/HTTPS), cho phép tạo quy tắc ngăn chặn SQL Injection, XSS, quét bot độc hại, và rate limiting.
- Security Group và NACL là tường lửa mạng cơ bản theo port/IP, không có khả năng nhận biết payload ứng dụng L7 hoặc chống DDoS tự động.
- GuardDuty là dịch vụ phát hiện mối đe dọa (Threat Detection), không trực tiếp đứng ra chặn traffic.

**Tài liệu tham khảo:** AWS Shield, AWS WAF, DDoS Protection
</details>

---

### Câu hỏi 9
Một ứng dụng phân bổ lưu lượng qua Application Load Balancer tới các EC2 instance trên nhiều AZ. Các instance này thỉnh thoảng phản hồi chậm trong chốc lát khiến Load Balancer hiểu nhầm là instance đã chết và ngắt kết nối. Cần điều chỉnh thông số nào trên Load Balancer?

A. Tăng thời gian giãn cách giữa các lần kiểm tra (Health check interval)  
B. Tăng ngưỡng số lần kiểm tra thất bại liên tiếp (Unhealthy threshold count)  
C. Dùng Health check grace period  
D. Tắt tính năng Health check  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Unhealthy threshold count**: Số lần kiểm tra thất bại liên tiếp bắt buộc trước khi Load Balancer chính thức đánh dấu một target là Unhealthy và ngừng chuyển traffic tới nó.
- Tăng thông số này giúp tránh việc một instance bị ngắt kết nối oan do các đợt tăng tải thoáng qua (transient spikes) trong khi ứng dụng vẫn đang hoạt động bình thường.
- Health check grace period là tính năng của Auto Scaling Group chứ không nằm trên Target Group của ELB.

**Tài liệu tham khảo:** ELB Health Checks, Health Check Configuration
</details>

---

### Câu hỏi 10
Một công ty muốn người dùng truy cập web được chuyển hướng đến hệ thống máy chủ đặt tại vị trí địa lý gần họ nhất (ví dụ người dùng Châu Âu đến máy chủ ở Frankfurt, người dùng Mỹ đến máy chủ ở Virginia). Nên chọn chính sách định tuyến nào trong Route 53?

A. Simple Routing  
B. Weighted Routing  
C. Geolocation Routing  
D. Latency-based Routing  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Geolocation Routing Policy**: Định tuyến yêu cầu DNS dựa trên **vị trí địa lý thực tế của người dùng** (theo châu lục, quốc gia hoặc bang). Rất phù hợp cho việc bản địa hóa nội dung ngôn ngữ và tuân thủ quy định pháp lý về lưu trữ dữ liệu.
- Lưu ý sự khác biệt với **Latency-based Routing**: Latency-based định tuyến dựa trên **độ trễ mạng thấp nhất** tới AWS Region (không nhất thiết phải cùng quốc gia).

**Tài liệu tham khảo:** Route 53 Routing Policies, Geolocation Routing
</details>

---

### Câu hỏi 11
Một Security Group có luật Inbound cho phép cổng 443 (HTTPS) từ `0.0.0.0/0`. Cần phải thêm luật Outbound nào để gói tin phản hồi có thể gửi trả lại cho client?

A. Cho phép cổng 443 gửi ra `0.0.0.0/0` ở phần Outbound  
B. Cho phép các cổng ephemeral ports gửi ra ở phần Outbound  
C. Không cần thêm bất kỳ luật Outbound nào  
D. Mở toàn bộ traffic Outbound  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Security Groups có cơ chế Stateful (Có trạng thái)**: Khi một kết nối Inbound đã được luật cho phép đi vào, toàn bộ luồng dữ liệu phản hồi (return traffic) của kết nối đó sẽ **tự động được thông qua** ở chiều Outbound mà không cần cấu hình thêm bất kỳ luật Outbound nào.
- (Ngược lại, Network ACL là Stateless nên bắt buộc phải mở luật cả 2 chiều).

**Tài liệu tham khảo:** Security Groups, Stateful Firewalls
</details>

---

### Câu hỏi 12
Một công ty phát hiện một dải địa chỉ IP độc hại đang liên tục gửi các request tấn công phá hoại vào hệ thống. Giải pháp nào ở tầng mạng cho phép CHẶN (DENY) đích danh các địa chỉ IP này?

A. Tạo luật Deny trong Security Group  
B. Tạo luật Deny trong Network ACL (NACL)  
C. Tạo IP Set Rule trong AWS WAF  
D. Cả B và C đều khả thi tùy theo tầng mạng và ứng dụng  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: D (B hoặc C tùy ngữ cảnh)**

**Giải thích:**
- **Ở tầng mạng (Layer 4)**: **Network ACL (NACL)** hỗ trợ luật DENY tường minh theo dải IP và số thứ tự ưu tiên.
- **Ở tầng ứng dụng (Layer 7)**: **AWS WAF** hỗ trợ cấu hình IP Set Match Rules để chặn các IP độc hại ở cấp độ CloudFront hoặc Application Load Balancer.
- **Security Group KHÔNG THỂ sử dụng** vì SG chỉ hỗ trợ luật ALLOW (Cho phép), hoàn toàn không có tính năng tạo luật DENY.

**Tài liệu tham khảo:** Network ACLs, AWS WAF, IP Blocking
</details>

---

### Câu hỏi 13
Một công ty có hai VPC trong cùng một Region và muốn các máy chủ trong 2 VPC này có thể giao tiếp riêng tư với nhau qua mạng nội bộ AWS. Cần cấu hình giải pháp nào?

A. Internet Gateway  
B. VPC Peering  
C. AWS Transit Gateway  
D. VPN Connection  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **VPC Peering** là giải pháp kết nối mạng riêng tư trực tiếp 1-1 giữa hai VPC trong cùng hoặc khác Region.
- Lưu lượng truyền tải hoàn toàn trên hạ tầng cáp quang của AWS, không đi qua Internet công cộng, không bị nghẽn băng thông và không có điểm lỗi đơn lẻ (no single point of failure).
- Điều kiện: Hai VPC **không được trùng lặp dải IP CIDR** và cần cập nhật bảng Route Table của cả 2 VPC.

**Tài liệu tham khảo:** VPC Peering, VPC Connectivity
</details>

---

### Câu hỏi 14
Một ứng dụng web chạy trên EC2 instances yêu cầu duy trì kết nối của từng người dùng luôn trỏ về đúng instance ban đầu trong suốt phiên làm việc (Session Persistence). Cần kích hoạt tính năng nào trên Application Load Balancer?

A. Cross-Zone Load Balancing  
B. Connection Draining  
C. Sticky Sessions  
D. Health Checks  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Sticky Sessions (Session Affinity)**: Tính năng giúp Load Balancer định tuyến tất cả các request tiếp theo của cùng một client về đúng một target/instance cụ thể ban đầu bằng cách sử dụng HTTP cookie (cookie do load balancer tạo hoặc do ứng dụng chỉ định).
- Connection Draining (Deregistration Delay) là tính năng cho phép các kết nối dở dang hoàn tất trước khi gỡ bỏ instance khỏi target group.

**Tài liệu tham khảo:** Sticky Sessions, Session Persistence
</details>

---

### Câu hỏi 15
Một công ty muốn sử dụng tên miền tùy biến của riêng họ (ví dụ `app.mycompany.com`) với mạng phân phối nội dung CloudFront qua giao thức HTTPS bảo mật. Cần cấu hình những gì?

A. Chỉ cần bản ghi CNAME trong Route 53  
B. Đăng ký chứng chỉ SSL/TLS trên AWS Certificate Manager (ACM) tại Region us-east-1 và tạo bản ghi Alias trong Route 53  
C. Khai báo CloudFront Custom Origin  
D. Đặt tên S3 bucket trùng với tên miền  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Để dùng tên miền tùy biến với CloudFront qua HTTPS:
  1. Yêu cầu chứng chỉ SSL/TLS trên **AWS Certificate Manager (ACM)** bắt buộc phải nằm tại Region **us-east-1 (N. Virginia)** vì CloudFront là dịch vụ toàn cầu.
  2. Thêm tên miền vào mục Alternate Domain Names (CNAMEs) của CloudFront distribution và liên kết chứng chỉ ACM.
  3. Tạo bản ghi **Alias Record** trong Route 53 trỏ tên miền về địa chỉ phân phối của CloudFront.

**Tài liệu tham khảo:** CloudFront Custom Domains, ACM with CloudFront
</details>

---

### Câu hỏi 16
Một tập đoàn cần thiết lập một kiến trúc kết nối có độ sẵn sàng tối đa (Maximum High Availability) giữa Trung tâm Dữ liệu on-premises và môi trường AWS. Giải pháp nào nên được triển khai?

A. Một đường kết nối Direct Connect duy nhất  
B. Hai đường Direct Connect riêng biệt tại hai địa điểm kết nối (DX locations) khác nhau  
C. Thiết lập Site-to-Site VPN để làm đường truyền dự phòng (Backup) cho Direct Connect  
D. Kết hợp cả B và C để đạt mức độ dự phòng tối đa  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: D**

**Giải thích:**
- Để đạt độ sẵn sàng cao nhất (99.99% SLA):
  - Triển khai **hai kết nối AWS Direct Connect độc lập** đặt tại hai vị trí kết nối vật lý khác nhau.
  - Cấu hình thêm **AWS Site-to-Site VPN** làm kênh dự phòng khẩn cấp tự động chuyển đổi khi toàn bộ hạ tầng cáp Direct Connect gặp sự cố ngoài ý muốn.
  - Triển khai router khách hàng kép (redundant customer gateways) để triệt tiêu mọi điểm lỗi đơn lẻ.

**Tài liệu tham khảo:** Direct Connect High Availability, Hybrid Network HA
</details>

---

### Câu hỏi 17
Một kiến trúc đám mây lai (Hybrid Cloud) cần các máy chủ tại trung tâm dữ liệu on-premises có thể phân giải các tên miền DNS nội bộ của các tài nguyên chạy trong AWS VPC, và ngược lại. Cần cấu hình thành phần nào?

A. VPC Peering  
B. Route 53 Private Hosted Zone  
C. Route 53 Resolver Endpoints (Inbound và Outbound)  
D. AWS PrivateLink  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **Route 53 Resolver Endpoints**:
  - **Inbound Endpoint**: Nhận các truy vấn DNS gửi từ DNS Server của mạng on-premises tới để phân giải tên miền trong AWS VPC Private Hosted Zone.
  - **Outbound Endpoint**: Gửi các truy vấn DNS từ VPC ra ngoài tới máy chủ DNS của on-premises dựa trên các bộ quy tắc chuyển tiếp (Forwarding Rules).

**Tài liệu tham khảo:** Route 53 Resolver, Hybrid DNS
</details>

---

### Câu hỏi 18
Một công ty muốn chia sẻ một dịch vụ nội bộ (được cân bằng tải bởi Network Load Balancer) từ VPC của họ cho hàng trăm VPC của khách hàng/đối tác mà không cần phải thiết lập VPC Peering hay mở dịch vụ ra ngoài Internet. Dịch vụ nào cho phép thực hiện việc này?

A. VPC Peering  
B. AWS PrivateLink (VPC Endpoint Services)  
C. Transit Gateway  
D. VPN Connection  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS PrivateLink**:
  - Bên cung cấp (Service Provider) tạo một **VPC Endpoint Service** đứng sau NLB.
  - Khách hàng (Consumer) tạo một **Interface VPC Endpoint** trong VPC của họ.
  - Kết nối hoàn toàn qua mạng riêng nội bộ của AWS, không lo trùng lặp dải IP (no overlapping CIDR issues), không cần cấp quyền truy cập toàn bộ mạng như VPC Peering.

**Tài liệu tham khảo:** AWS PrivateLink, VPC Endpoint Services
</details>

---

### Câu hỏi 19
Một hệ thống ứng dụng game toàn cầu chạy trên giao thức TCP/UDP cần tăng tốc độ kết nối cho người dùng trên khắp thế giới bằng cách cung cấp địa chỉ IP tĩnh cố định (Static Anycast IPs) và định tuyến tối ưu trên mạng trục AWS. Dịch vụ nào là PHÙ HỢP NHẤT?

A. Amazon CloudFront  
B. AWS Global Accelerator  
C. Route 53 với Latency Routing  
D. Elastic Load Balancing  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Global Accelerator**:
  - Cung cấp **2 địa chỉ IP tĩnh Anycast** cố định trên toàn cầu làm đầu mối kết nối duy nhất.
  - Đón nhận lưu lượng tại Edge Location gần người dùng nhất và truyền dữ liệu qua mạng trục cáp quang riêng của AWS.
  - Hỗ trợ tốt cho cả các ứng dụng **phi HTTP (TCP, UDP, Gaming, VoIP, IoT)**.
  - Tự động chuyển vùng (failover) cực nhanh (< 30 giây) nhờ kiểm tra sức khỏe liên tục.
- CloudFront chỉ tối ưu cho các giao thức web HTTP/HTTPS và có cơ chế cache, không phù hợp cho UDP game server thô.

**Tài liệu tham khảo:** AWS Global Accelerator, Global Traffic Management
</details>

---

### Câu hỏi 20
Một ứng dụng web thường xuyên bị các đợt lưu lượng truy cập tăng vọt đột biến do người dùng gửi quá nhiều request. Đội ngũ muốn giới hạn tốc độ truy vấn (Rate Limiting) để bảo vệ các máy chủ backend. Cần thiết lập tính năng này ở tầng nào?

A. Cấu hình trên Network ACL (NACL)  
B. NACL không hỗ trợ Rate Limiting, phải sử dụng AWS WAF Rate-based Rules  
C. Cấu hình Connection Draining  
D. Mở toàn bộ traffic trên NACL  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Network ACL (NACL)** là tường lửa phi trạng thái ở tầng Layer 4, chỉ hỗ trợ quy tắc Allow/Deny theo IP và Port, **hoàn toàn không hỗ trợ giới hạn tốc độ truy cập (Rate Limiting)**.
- **AWS WAF** cung cấp tính năng **Rate-based Rules** ở tầng 7: Cho phép tự động chặn hoặc áp dụng CAPTCHA đối với các địa chỉ IP gửi vượt quá một ngưỡng request nhất định (ví dụ > 2000 requests) trong cửa sổ thời gian 5 phút.

**Tài liệu tham khảo:** AWS WAF Rate Limiting, DDoS Protection
</details>

---

### Câu hỏi 21
Một công ty phát triển trò chơi di động cần mang lại trải nghiệm tương tác nhiều người chơi với độ trễ cực thấp (< 10ms) cho các game thủ kết nối qua mạng 5G tại các thành phố lớn. Giải pháp phải triển khai tài nguyên tính toán và lưu trữ của AWS ngay tại rìa hạ tầng của các nhà mạng viễn thông. Họ nên chọn dịch vụ nào?

A. AWS Wavelength  
B. Amazon CloudFront  
C. AWS Outposts  
D. AWS Direct Connect  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS Wavelength** tích hợp tài nguyên tính toán và lưu trữ của AWS ngay bên trong các trung tâm dữ liệu của nhà mạng viễn thông 5G.
- Giúp dữ liệu từ thiết bị 5G của người dùng đi thẳng tới server xử lý tại trạm viễn thông mà không cần đi vòng qua mạng Internet công cộng, đem lại độ trễ dưới 10 mili-giây.
- CloudFront là CDN phân phối nội dung tĩnh/động, không phải môi trường chạy ứng dụng game logic chuyên sâu.
- AWS Outposts dùng để triển khai rack phần cứng của AWS tại phòng máy on-premises của doanh nghiệp.

**Tài liệu tham khảo:** AWS Wavelength, Edge Computing
</details>

---

## Tổng kết Chương Mạng và Truyền thông (Networking)

**Tổng số câu hỏi**: 21  
**Các chủ đề đã bao phủ**:
- Amazon VPC (CIDR, Subnets, Route Tables, 5 Reserved IPs)
- NAT Gateway vs NAT Instance
- VPC Endpoints (Gateway Endpoint vs Interface Endpoint PrivateLink)
- Security Groups (Stateful) vs Network ACLs (Stateless)
- AWS Direct Connect & Hybrid Connectivity SLA 99.99%
- AWS Transit Gateway vs VPC Peering
- Route 53 Routing Policies (Geolocation, Latency, Failover, Weighted...)
- Route 53 Resolver (Inbound/Outbound Endpoints cho Hybrid DNS)
- Elastic Load Balancing (ALB, NLB, Sticky Sessions, Health Checks)
- CloudFront (ACM us-east-1, Alias records, Custom Domains, OAC)
- AWS Global Accelerator (Anycast Static IPs, TCP/UDP)
- AWS WAF & AWS Shield (DDoS & L7 Protection, Rate Limiting)
- AWS Wavelength (5G Edge Computing)
