# Module 06: Mạng Và Phân Phối Nội Dung (Networking & Content Delivery)

## Tổng Quan
Mạng là phần rất quan trọng trong kiến trúc giải pháp AWS. Module này trình bày VPC, Route 53, CloudFront và các dịch vụ mạng khác.

## Mục Tiêu Học Tập
- Thiết kế và triển khai VPC với subnet, route table và gateway
- Cấu hình Route 53 để quản lý DNS và các routing policy
- Phân phối nội dung bằng CloudFront
- Hiểu các lựa chọn Direct Connect và VPN
- Nắm vững security group và NACL

---

## 1. Amazon VPC (Virtual Private Cloud)

### VPC là gì?
- **Mạng cô lập về mặt logic** trên AWS cloud
- **Tài nguyên cấp Region** (trải trên mọi AZ trong Region)
- Bạn kiểm soát dải IP, subnet, route table, gateway
- Tối đa **5 VPC mỗi Region** (soft limit, xin tăng được)

### CIDR (Classless Inter-Domain Routing)
- Phương pháp cấp phát địa chỉ IP
- Định dạng: `a.b.c.d/x`, trong đó x là subnet mask (0-32)
- Ví dụ: `10.0.0.0/16` = 65.536 địa chỉ IP
- **Kích thước CIDR block cho phép**: từ /16 đến /28

**Dải IP riêng (RFC 1918)**:
- `10.0.0.0/8` → 10.0.0.0 đến 10.255.255.255
- `172.16.0.0/12` → 172.16.0.0 đến 172.31.255.255
- `192.168.0.0/16` → 192.168.0.0 đến 192.168.255.255

### Thành phần của VPC

#### Subnet
- **Gắn với một AZ**
- **Public Subnet**: có route tới Internet Gateway
- **Private Subnet**: không có route ra Internet
- **AWS giữ lại 5 IP** trong mỗi subnet (4 đầu + 1 cuối)
  - Ví dụ với `10.0.0.0/24`:
    - `10.0.0.0`: địa chỉ mạng
    - `10.0.0.1`: router của VPC
    - `10.0.0.2`: DNS server
    - `10.0.0.3`: dự phòng cho tương lai
    - `10.0.0.255`: broadcast (không hỗ trợ nhưng vẫn giữ)

#### Internet Gateway (IGW)
- Cho phép VPC giao tiếp với Internet
- **Mỗi VPC một IGW**
- Mở rộng theo chiều ngang, dự phòng, sẵn sàng cao
- Thực hiện NAT cho instance có public IPv4

#### NAT Gateway
- **Dịch vụ NAT do AWS quản lý**
- Cho instance trong private subnet truy cập ra Internet
- **Được tạo trong một AZ cụ thể**
- Dùng Elastic IP
- **Trả tiền theo giờ + lượng dữ liệu xử lý**
- **Băng thông 5 Gbps** (mở rộng tới 45 Gbps)
- Sẵn sàng cao trong phạm vi một AZ (muốn dự phòng thì tạo ở nhiều AZ)

**NAT Gateway và NAT Instance**:
| Tính năng | NAT Gateway | NAT Instance |
|-----------|-------------|--------------|
| Quản lý | AWS quản lý | Tự quản lý |
| Băng thông | 5-45 Gbps | Tuỳ loại instance |
| HA | HA trong một AZ | Dùng script để failover |
| Chi phí | Theo giờ + GB | Chi phí instance |
| Security Group | Không gắn được | Gắn được |
| Bastion | Không làm bastion được | Làm được |

#### Route Table
- Điều khiển việc định tuyến lưu lượng
- Mỗi subnet phải gắn với một route table
- **Main route table**: mặc định cho subnet không gắn riêng

Ví dụ route table của public subnet:
```
Destination       Target
10.0.0.0/16      local
0.0.0.0/0        igw-xxxxx
```

Ví dụ route table của private subnet:
```
Destination       Target
10.0.0.0/16      local
0.0.0.0/0        nat-xxxxx
```

---

## 2. Bảo Mật VPC

### Security Group (SG)
- Firewall **stateful** (lưu lượng trả về tự động được phép)
- Hoạt động ở **cấp instance**
- **Chỉ có rule Allow** (không có deny)
- Mặc định **chặn** mọi inbound
- Mặc định **cho phép** mọi outbound
- Tham chiếu được security group khác

Ví dụ rule của security group:
```
Inbound:
Type        Protocol  Port    Source
HTTP        TCP       80      0.0.0.0/0
HTTPS       TCP       443     0.0.0.0/0
SSH         TCP       22      my-ip/32
Custom      TCP       3000    sg-xxxxx (SG của tầng app)

Outbound:
Type        Protocol  Port    Destination
All traffic All       All     0.0.0.0/0
```

### Network ACL (NACL)
- Firewall **stateless** (lưu lượng trả về phải được cho phép tường minh)
- Hoạt động ở **cấp subnet**
- Có **cả Allow và Deny**
- Rule được xét theo **thứ tự số** (nhỏ trước)
- NACL mặc định **cho phép tất cả** inbound/outbound
- NACL tự tạo mặc định **chặn tất cả** inbound/outbound

**NACL và Security Group**:
| Tính năng | NACL | Security Group |
|-----------|------|----------------|
| Cấp độ | Subnet | Instance |
| Rule | Allow + Deny | Chỉ Allow |
| Stateful | Không (stateless) | Có (stateful) |
| Thứ tự | Đánh số, xét theo thứ tự | Xét toàn bộ rule |
| Mặc định | Cho phép tất cả | Chặn mọi inbound |

Ví dụ NACL:
```
Inbound:
Rule #  Type        Protocol  Port    Source          Allow/Deny
100     HTTP        TCP       80      0.0.0.0/0       ALLOW
200     HTTPS       TCP       443     0.0.0.0/0       ALLOW
300     SSH         TCP       22      10.0.0.0/16     ALLOW
*       All traffic All       All     0.0.0.0/0       DENY

Outbound:
Rule #  Type        Protocol  Port    Destination     Allow/Deny
100     Custom      TCP       1024-65535  0.0.0.0/0   ALLOW (ephemeral)
*       All traffic All       All     0.0.0.0/0       DENY
```

---

## 3. Kết Nối VPC

### VPC Peering
- Nối **hai VPC** riêng tư qua mạng AWS
- **Không bắc cầu (non-transitive)** - mỗi cặp phải tạo peering riêng
- Peering được giữa các Region và tài khoản
- **CIDR block không được trùng nhau**
- Phải cập nhật route table ở cả hai VPC

### VPC Endpoint
- Truy cập dịch vụ AWS **không cần Internet Gateway**
- Đi hoàn toàn trong mạng riêng của AWS
- **Dựa trên AWS PrivateLink**

#### Interface Endpoint (dựa trên PrivateLink)
- Là một **ENI** có private IP trong subnet của bạn
- Hỗ trợ hầu hết dịch vụ AWS
- **Trả tiền theo giờ + dữ liệu xử lý**
- Gắn được security group

#### Gateway Endpoint
- Là một **gateway** làm target trong route table
- **Miễn phí**
- Chỉ cho **S3 và DynamoDB**
- Khai báo trong route table

Ví dụ route table có Gateway Endpoint:
```
Destination            Target
10.0.0.0/16           local
pl-xxxxx (S3 prefix)  vpce-xxxxx
```

### AWS PrivateLink
- Mở dịch vụ cho hàng nghìn VPC một cách an toàn
- **Phía VPC cung cấp dịch vụ**: Network Load Balancer
- **Phía VPC khách hàng**: Interface Endpoint (ENI)
- Không cần VPC peering, IGW, NAT, route table
- **Cách tốt nhất để mở dịch vụ cho VPC khác**

### Transit Gateway
- Mô hình mạng **hub-and-spoke**
- Kết nối **hàng nghìn VPC** và mạng on-premises
- **Tài nguyên cấp Region** (peering được giữa các Region)
- Dùng được với Direct Connect, VPN
- Có route table để điều khiển luồng lưu lượng
- Hỗ trợ **IP multicast** (dịch vụ AWS duy nhất làm được)

---

## 4. Kết Nối Hybrid

### AWS Site-to-Site VPN
- Nối mạng on-premises với AWS
- Kết nối **được mã hoá** qua Internet
- **Hai VPN tunnel** để dự phòng
- **Thiết lập nhanh** (vài phút)

**Thành phần**:
- **Virtual Private Gateway (VGW)**: đầu tập trung VPN phía AWS
- **Customer Gateway (CGW)**: thiết bị/phần mềm phía khách hàng

**Hạn chế**:
- Đi qua Internet công cộng (băng thông/độ trễ thay đổi)
- Tốc độ bị giới hạn bởi đường Internet

### AWS Direct Connect (DX)
- **Kết nối riêng chuyên dụng** từ on-premises tới AWS
- **Hiệu năng mạng ổn định**
- **Giảm chi phí băng thông** khi lưu lượng lớn
- **Mất hơn 1 tháng để thiết lập**

**Loại kết nối**:
- **Dedicated Connection**: 1 Gbps, 10 Gbps, 100 Gbps
- **Hosted Connection**: 50 Mbps đến 10 Gbps (qua AWS Partner)

**Direct Connect Gateway**:
- Kết nối tới **nhiều VPC** ở các Region khác nhau (cùng tài khoản)

**Direct Connect + VPN**:
- Chạy VPN trên Direct Connect để có kết nối mã hoá IPsec
- Thêm một lớp bảo mật

### AWS Client VPN
- Dịch vụ **OpenVPN được quản lý**
- Cho từng người dùng kết nối vào AWS hoặc on-premises
- **Kết nối TLS an toàn**
- Dùng AWS PrivateLink

---

## 5. Amazon Route 53

### Route 53 là gì?
- Dịch vụ **DNS** sẵn sàng cao, mở rộng tốt
- **SLA sẵn sàng 100%**
- Đăng ký tên miền
- Định tuyến DNS
- Health check

### Loại record của Route 53
- **A**: địa chỉ IPv4
- **AAAA**: địa chỉ IPv6
- **CNAME**: hostname trỏ tới hostname (không dùng được cho zone apex)
- **Alias**: trỏ tới tài nguyên AWS (dùng được cho zone apex)
- **NS**: name server của hosted zone
- **MX**: mail server
- **TXT**: thông tin dạng văn bản
- **SOA**: start of authority
- **CAA**: uỷ quyền cho certificate authority

### Hosted Zone
- Nơi chứa các DNS record
- **Public Hosted Zone**: định tuyến lưu lượng Internet
- **Private Hosted Zone**: định tuyến trong VPC
- **$0.50 mỗi hosted zone/tháng**

### Routing Policy của Route 53

#### 1. Simple Routing
- Trỏ tới **một tài nguyên**
- Có thể trả về **nhiều giá trị** (client chọn ngẫu nhiên)
- Không có health check

#### 2. Weighted Routing
- Chia lưu lượng theo **trọng số (weight)**
- Trọng số: 0-255
- Trường hợp dùng: cân bằng tải, A/B testing
- Hỗ trợ health check

Ví dụ:
```
Record 1: 70% lưu lượng (weight 70)
Record 2: 20% lưu lượng (weight 20)
Record 3: 10% lưu lượng (weight 10)
```

#### 3. Latency Routing
- Định tuyến theo **độ trễ thấp nhất**
- AWS đo độ trễ từ người dùng tới các Region
- Hỗ trợ health check

#### 4. Failover Routing
- Failover kiểu active-passive
- Record **Primary** và **Secondary**
- Health check trên primary
- Primary không khoẻ thì tự chuyển sang secondary

#### 5. Geolocation Routing
- Định tuyến theo **vị trí địa lý của người dùng**
- Chỉ định theo châu lục, quốc gia hoặc bang của Mỹ
- Có **vị trí mặc định** khi không khớp
- Trường hợp dùng: bản địa hoá nội dung, giới hạn phân phối

#### 6. Geoproximity Routing
- Định tuyến theo **vị trí địa lý** của người dùng và tài nguyên
- Dùng **bias** để dịch chuyển lưu lượng (1 đến 99 = mở rộng, -1 đến -99 = thu hẹp)
- Bắt buộc dùng **Route 53 Traffic Flow**

#### 7. Multi-Value Answer Routing
- Trả về **nhiều giá trị/tài nguyên** (tối đa 8)
- Health check cho từng giá trị
- **Không thay thế được ELB** (cân bằng tải phía client)

### Health Check của Route 53
- Giám sát tình trạng endpoint
- **Các loại**:
  - Giám sát endpoint (IP hoặc tên miền)
  - Calculated health check (kết hợp nhiều kết quả)
  - CloudWatch alarm (cho tài nguyên private)
- Máy kiểm tra ở **nhiều nơi trên thế giới** (mặc định 15)
- Chu kỳ: 30 giây (standard) hoặc 10 giây (fast)
- Tích hợp với CloudWatch alarm

### Route 53 Traffic Flow
- Trình soạn trực quan cho cấu hình định tuyến phức tạp
- Có quản lý phiên bản
- Dùng lại được cho nhiều hosted zone

### DNSSEC
- Chống giả mạo DNS (DNS spoofing)
- Route 53 hỗ trợ:
  - **DNSSEC cho đăng ký tên miền**
  - **DNSSEC signing** (không tự động, phải cấu hình)

---

## 6. Amazon CloudFront

### CloudFront là gì?
- **Mạng phân phối nội dung (CDN)**
- **Hơn 400 Point of Presence** trên toàn cầu
- Chống DDoS, tích hợp AWS Shield, AWS WAF
- Cache nội dung tại edge location
- Giảm độ trễ cho người dùng

### Origin của CloudFront
- **S3 Bucket**:
  - Phân phối file toàn cầu
  - Tăng bảo mật bằng Origin Access Control (OAC)
  - Dùng được làm đầu vào (upload lên S3)
- **Custom Origin (HTTP)**:
  - ALB, EC2 instance, S3 website
  - Bất kỳ backend HTTP nào

### CloudFront và S3 Cross-Region Replication

| CloudFront | S3 CRR |
|------------|--------|
| Mạng edge toàn cầu | Chọn Region cụ thể |
| File được cache theo TTL | File sao chép gần thời gian thực |
| Hợp với nội dung tĩnh | Hợp với nội dung động |
| Chỉ đọc | Đọc-ghi |

### Cache của CloudFront
- **Cache theo**:
  - Header
  - Query string
  - Cookie
- Mỗi edge location có cache riêng
- **TTL** (Time To Live): 0 giây đến 1 năm
- Invalidate cache: toàn bộ hoặc theo đường dẫn

### Bảo mật CloudFront

**Geo Restriction (giới hạn địa lý)**
- Danh sách cho phép hoặc danh sách chặn theo quốc gia
- Trường hợp dùng: luật bản quyền

**HTTPS**
- **Viewer Protocol Policy**:
  - Chuyển hướng HTTP sang HTTPS
  - Chỉ HTTPS
- **Origin Protocol Policy**:
  - Chỉ HTTP
  - Chỉ HTTPS
  - Theo viewer (Match viewer)

**Signed URL / Signed Cookie**
- Kiểm soát quyền xem nội dung
- **Signed URL**: cho từng file
- **Signed Cookie**: cho nhiều file
- Gắn policy (hạn URL, dải IP, trusted signer)
- Dùng tài khoản AWS (root) hoặc CloudFront Key Pair (không khuyến nghị)

**CloudFront Signed URL và S3 Pre-Signed URL**:
| CloudFront Signed URL | S3 Pre-Signed URL |
|----------------------|-------------------|
| Truy cập theo đường dẫn (nhiều file) | Truy cập từng file |
| Key pair dùng chung cả tài khoản | Ký bằng IAM principal |
| Lọc theo IP, ngày, hạn | Thời hạn giới hạn |
| Tận dụng được cache | Truy cập thẳng S3 |

**Field-Level Encryption**
- Mã hoá riêng từng trường ngay tại edge
- Dùng mã hoá bất đối xứng
- Tối đa 10 trường
- Trường hợp dùng: bảo vệ dữ liệu nhạy cảm (thẻ tín dụng)

### Price Class của CloudFront
- **Price Class All**: mọi edge location (hiệu năng tốt nhất)
- **Price Class 200**: phần lớn Region, bỏ các vùng đắt nhất
- **Price Class 100**: chỉ các vùng rẻ nhất

### Origin Group của CloudFront
- **Sẵn sàng cao** và **failover**
- Có origin chính và origin phụ
- Tự động failover khi lỗi

### CloudFront Functions và Lambda@Edge

| Tính năng | CloudFront Functions | Lambda@Edge |
|-----------|---------------------|-------------|
| **Runtime** | JavaScript | Node.js, Python |
| **Trigger** | Viewer request/response | Cả 4 sự kiện CloudFront |
| **Nơi chạy** | Edge location | Regional edge cache |
| **Thời gian tối đa** | < 1 ms | 5-10 giây |
| **Bộ nhớ tối đa** | 2 MB | 128 MB - 10 GB |
| **Trường hợp dùng** | Xử lý nhẹ, quy mô lớn | Tốn CPU, cần truy cập mạng |
| **Giá** | $0.10 mỗi triệu | $0.60 mỗi triệu + thời gian chạy |

---

## 7. AWS Global Accelerator

### Global Accelerator là gì?
- Cải thiện **tính sẵn sàng và hiệu năng** cho ứng dụng toàn cầu
- **2 địa chỉ IP Anycast** (tĩnh)
- Lưu lượng đi qua mạng toàn cầu của AWS
- Chống DDoS (AWS Shield)

### Global Accelerator và CloudFront

| Global Accelerator | CloudFront |
|-------------------|------------|
| Chuyển tiếp (proxy) lưu lượng tới ứng dụng | Cache nội dung |
| Hợp với TCP/UDP | Hợp với HTTP/HTTPS |
| Địa chỉ IP tĩnh | Địa chỉ IP động |
| Định tuyến xác định | Định tuyến theo nội dung |
| Game, IoT, VoIP | Nội dung web tĩnh/động |

---

## 8. AWS PrivateLink (VPC Endpoint Service)

### AWS PrivateLink là gì?
- Mở dịch vụ cho VPC khác một cách an toàn
- **Không cần VPC peering, IGW, NAT, route table**
- Cần **Network Load Balancer** (VPC cung cấp dịch vụ)
- Cần **ENI** (VPC khách hàng)
- Cách an toàn nhất để mở một dịch vụ

---

## Câu Hỏi Luyện Tập

1. **Thành phần VPC nào cho phép private subnet truy cập ra Internet (chiều đi)?**
   - A. Internet Gateway
   - B. NAT Gateway
   - C. Virtual Private Gateway
   - D. VPC Peering
   
   **Đáp án**: B

2. **Kích thước lớn nhất của một CIDR block trong VPC là gì?**
   - A. /8
   - B. /16
   - C. /24
   - D. /28
   
   **Đáp án**: B

3. **Routing policy nào của Route 53 dùng cho failover kiểu active-passive?**
   - A. Simple
   - B. Weighted
   - C. Failover
   - D. Latency
   
   **Đáp án**: C

4. **Security Group và NACL khác nhau thế nào?**
   - A. SG là stateful, NACL là stateless
   - B. SG là stateless, NACL là stateful
   - C. Cả hai đều stateful
   - D. Cả hai đều stateless
   
   **Đáp án**: A

---

## Bài Thực Hành

### Lab 1: VPC có public và private subnet
1. Tạo VPC với CIDR 10.0.0.0/16
2. Tạo public subnet (10.0.1.0/24)
3. Tạo private subnet (10.0.2.0/24)
4. Tạo và gắn Internet Gateway
5. Tạo NAT Gateway trong public subnet
6. Cấu hình route table
7. Khởi chạy EC2 trong mỗi subnet

### Lab 2: Security Group và NACL
1. Tạo security group cho tầng web (mở 80, 443)
2. Tạo security group cho tầng app (mở 3000 từ SG của web)
3. Cấu hình NACL cho subnet
4. Kiểm tra kết nối

### Lab 3: Routing Policy của Route 53
1. Đăng ký tên miền (hoặc dùng tên miền có sẵn)
2. Tạo hosted zone
3. Tạo A record với các routing policy khác nhau
4. Thử weighted routing
5. Cấu hình health check
6. Thử failover routing

### Lab 4: CloudFront Distribution
1. Tạo S3 bucket làm static website
2. Tạo CloudFront distribution
3. Cấu hình OAC cho S3 origin
4. Kiểm tra phân phối nội dung
5. Cấu hình cache invalidation

---

## Điểm Cần Nhớ

✅ VPC thuộc cấp Region, subnet gắn với một AZ  
✅ Public subnet dùng Internet Gateway, private subnet dùng NAT Gateway  
✅ Security Group là stateful (cấp instance), NACL là stateless (cấp subnet)  
✅ VPC Peering không bắc cầu, mỗi cặp phải tạo riêng  
✅ Gateway Endpoint (miễn phí) cho S3/DynamoDB, Interface Endpoint cho dịch vụ khác  
✅ Transit Gateway cho kết nối hub-and-spoke  
✅ Direct Connect cho kết nối riêng chuyên dụng (mất hơn 1 tháng để lắp)  
✅ Alias record của Route 53 trỏ được tới tài nguyên AWS (dùng được ở zone apex)  
✅ CloudFront để cache nội dung tĩnh, Global Accelerator để tăng hiệu năng TCP/UDP  
✅ Dùng health check của Route 53 để tự động failover  

---

## Tài Liệu Bổ Sung

- [Amazon VPC Documentation](https://docs.aws.amazon.com/vpc/)
- [Route 53 Developer Guide](https://docs.aws.amazon.com/route53/)
- [CloudFront Developer Guide](https://docs.aws.amazon.com/cloudfront/)
- [VPC Scenarios](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Scenarios.html)

---

**Module trước**: [Module 05: Database Services](../05-Database/README.md)  
**Module tiếp theo**: [Module 07: Security & Compliance](../07-Security/README.md)
