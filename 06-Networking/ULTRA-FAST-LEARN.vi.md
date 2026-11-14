# 06: Mạng và Truyền thông (Networking) - Tóm tắt Siêu Tốc 🚀

## Khái niệm Cơ bản về VPC (VPC Basics)
- Tài nguyên cấp **Vùng (Regional)** (bao trùm tất cả các AZ trong Region).
- **Tối đa 5 VPCs** trên mỗi region (giới hạn mềm - soft limit, có thể xin tăng).
- **Dải mạng CIDR cho phép**: từ `/16` (65,536 IPs) đến `/28` (16 IPs).
- **AWS bảo lưu 5 địa chỉ IP** trong mỗi subnet (4 IP đầu + 1 IP cuối).

### Dải địa chỉ IP nội bộ theo chuẩn RFC 1918 (Private IP Ranges)
- `10.0.0.0/8` → từ 10.0.0.0 đến 10.255.255.255 (Dành cho mạng doanh nghiệp lớn)
- `172.16.0.0/12` → từ 172.16.0.0 đến 172.31.255.255 (Dải mặc định AWS VPC thường dùng `172.31.0.0/16`)
- `192.168.0.0/16` → từ 192.168.0.0 đến 192.168.255.255 (Mạng gia đình, văn phòng nhỏ)

## Các Thành phần cốt lõi của VPC (VPC Components)

### Subnets (Mạng con)
- Gắn liền với **từng Availability Zone (AZ-specific)** (một subnet chỉ nằm trong duy nhất một AZ).
- **Public Subnet**: Có bảng định tuyến trỏ ra Internet Gateway (IGW).
- **Private Subnet**: Không có đường định tuyến trực tiếp ra Internet.
- **5 địa chỉ IP bị AWS bảo lưu** (Ví dụ subnet `10.0.0.0/24`):
  - `.0`: Network address (Địa chỉ mạng)
  - `.1`: AWS VPC Router
  - `.2`: DNS Resolver (AmazonProvidedDNS)
  - `.3`: AWS dự phòng cho tương lai
  - `.255`: Broadcast address (AWS không hỗ trợ broadcast trong VPC nhưng vẫn bảo lưu IP này)

### Internet Gateway (IGW)
- **Tối đa 1 IGW trên mỗi VPC**.
- Cho phép tài nguyên trong Public Subnet truy cập ra ngoài và nhận kết nối từ Internet (hai chiều).
- Tự động mở rộng theo chiều ngang (horizontally scaled), sẵn sàng cao (High Availability), không bị nghẽn băng thông.

### NAT Gateway
- Gắn với **từng AZ cụ thể** (cần tạo mỗi AZ 1 NAT Gateway nếu muốn kiến trúc HA đa vùng).
- Cho phép các tài nguyên trong **Private Subnet** kết nối ra Internet (chiều đi - outbound only: cập nhật OS, tải package), và **chặn mọi kết nối từ ngoài Internet đi vào (inbound)**.
- **Dịch vụ được AWS quản lý toàn diện (Managed)**: Băng thông tự mở rộng từ 5 Gbps đến 100 Gbps.
- **NAT Instance**: Máy ảo EC2 tự cấu hình script NAT, rẻ hơn nhưng phải tự quản lý, bảo trì và không có sẵn tính năng HA.

### Bảng Định tuyến (Route Tables)
- Kiểm soát hướng đi của lưu lượng mạng (routing) từ các subnet.
- **Main Route Table**: Bảng định tuyến mặc định gắn với VPC khi tạo mới.
- **Custom Route Tables**: Bảng định tuyến tùy biến được liên kết tường minh với từng Subnet.
- **Quy tắc ưu tiên**: Tuyến đường cụ thể nhất (Longest Prefix Match / Most specific route) luôn giành chiến thắng.

## Bảo mật Mạng trong VPC (Security)

### Security Groups (SG)
- **Cơ chế Stateful (Có trạng thái)**: Khi inbound traffic được cho phép, outbound return traffic tự động được thông qua (và ngược lại).
- **Chỉ có luật ALLOW (Cho phép)**: Không thể tạo luật DENY tường minh.
- Hoạt động ở **cấp độ Instance (Card mạng ảo ENI)**.
- Thiết lập mặc định: Chặn toàn bộ Inbound, cho phép toàn bộ Outbound.
- Có thể tham chiếu chéo tới một Security Group khác làm nguồn/đích thay vì chỉ dùng dải IP CIDR.

### Network ACL (NACL)
- **Cơ chế Stateless (Phi trạng thái)**: Phải cấu hình luật tường minh cho cả hai chiều Inbound và Outbound (bao gồm cả cổng ephemeral ports 1024-65535 cho return traffic).
- Hỗ trợ cả luật **ALLOW và DENY** (Rất hữu ích để chặn IP cụ thể của kẻ tấn công).
- Hoạt động ở **cấp độ Subnet**.
- Các quy tắc được đánh số (Rule Numbers) và xét duyệt theo thứ tự từ nhỏ đến lớn (số nhỏ nhất được ưu tiên trước, gặp luật khớp là dừng).
- Default NACL: Cho phép toàn bộ Inbound/Outbound.
- Custom NACL mới tạo: Mặc định chặn toàn bộ Inbound/Outbound.

### Bảng so sánh Security Group vs NACL
| Đặc điểm | Security Group | NACL |
|---|---|---|
| **Cấp độ áp dụng** | Instance / ENI | Subnet |
| **Trạng thái lưu vết** | Stateful (Có lưu vết) | Stateless (Không lưu vết) |
| **Loại quy tắc** | Chỉ hỗ trợ ALLOW | Hỗ trợ cả ALLOW và DENY |
| **Thứ tự đánh giá** | Đánh giá toàn bộ các luật | Xét theo thứ tự số tăng dần (Rule Number) |
| **Phạm vi hiệu lực** | Phải gán cụ thể cho từng ENI/EC2 | Tự động áp dụng cho tất cả tài nguyên trong Subnet |

## Kết nối Mạng VPC (VPC Connectivity)

### VPC Peering
- Kết nối trực tiếp giữa **2 VPC** (cùng Region hoặc khác Region).
- **Không có tính chất bắc cầu (Not transitive)**: Nếu A nối với B, B nối với C, thì A KHÔNG THỂ nói chuyện với C (muốn nói chuyện phải tạo peering A-C trực tiếp).
- Các dải IP CIDR giữa 2 VPC **tuyệt đối không được trùng lặp (No overlapping CIDRs)**.
- Cần cập nhật Route Table ở cả 2 phía VPC sau khi tạo peering.

### VPC Endpoints
- Kết nối **riêng tư bảo mật** từ VPC tới các dịch vụ AWS mà không cần qua Internet Gateway, NAT Gateway hay VPN.
- **Gateway Endpoint**: Dành riêng cho **Amazon S3** và **DynamoDB** (Hoàn toàn MIỄN PHÍ, định tuyến thông qua Route Table).
- **Interface Endpoint**: Dành cho hầu hết các dịch vụ AWS còn lại (Sử dụng công nghệ AWS PrivateLink, cấp phát một card mạng ảo ENI mang IP nội bộ, có tính phí theo giờ và dung lượng dữ liệu).

### AWS Transit Gateway
- Đóng vai trò như một Router trung tâm theo mô hình **Hub-and-Spoke** (trục bánh xe và nan hoa).
- Kết nối hàng nghìn VPC, tài nguyên on-premises qua một đầu mối tập trung duy nhất.
- Hỗ trợ định tuyến **bắc cầu (Transitive routing)**.
- Tích hợp mượt mà với AWS Direct Connect và AWS Site-to-Site VPN.

### AWS Site-to-Site VPN
- Kết nối mạng nội bộ on-premises với AWS qua đường truyền Internet công cộng được **mã hóa bảo mật qua giao thức IPsec**.
- **Virtual Private Gateway (VGW)**: Điểm cuối VPN phía AWS VPC.
- **Customer Gateway (CGW)**: Thiết bị vật lý hoặc phần mềm VPN phía người dùng/doanh nghiệp.
- Thiết lập nhanh chóng nhưng băng thông và độ trễ phụ thuộc vào đường truyền Internet.

### AWS Direct Connect (DX)
- Đường truyền cáp vật lý **riêng biệt, chuyên dụng (Dedicated private connection)** từ Data Center của khách hàng trực tiếp tới AWS (hoàn toàn không đi qua mạng Internet công cộng).
- Đem lại độ trễ mạng ổn định nhất quán, băng thông cực lớn (1 Gbps, 10 Gbps hoặc 100 Gbps), tiết kiệm chi phí truyền dữ liệu dung lượng khủng.
- Thời gian triển khai kéo dài từ **vài tuần đến vài tháng**.

## Dịch vụ DNS Amazon Route 53

### 7 Chính sách Định tuyến (Routing Policies)
1. **Simple Routing**: Định tuyến đơn giản tới một tài nguyên duy nhất (không hỗ trợ kiểm tra tình trạng health checks).
2. **Weighted Routing**: Phân bổ lưu lượng theo tỷ lệ phần trăm (%) tới các tài nguyên khác nhau (Rất tốt cho thử nghiệm A/B testing).
3. **Latency Routing**: Tự động chuyển hướng người dùng tới AWS Region có độ trễ mạng thấp nhất với họ.
4. **Failover Routing**: Thiết lập tài nguyên Chính (Primary) và Phụ dự phòng (Secondary) dùng cho khắc phục thảm họa (Disaster Recovery).
5. **Geolocation Routing**: Định tuyến dựa trên vị trí địa lý của người dùng (quốc gia, châu lục, bang của Mỹ).
6. **Geoproximity Routing**: Định tuyến dựa trên khoảng cách địa lý giữa người dùng và tài nguyên, có thể điều chỉnh độ ưu tiên qua tham số Bias.
7. **Multi-value Answer Routing**: Trả về tối đa 8 bản ghi IP khỏe mạnh (tương tự Simple Routing nhưng có tích hợp Health Checks).

### Kiểm tra Tình trạng (Health Checks)
- Giám sát các endpoint qua HTTP, HTTPS, TCP.
- Chu kỳ kiểm tra: 30 giây (tiêu chuẩn) hoặc 10 giây (nhanh - fast check).
- Ngưỡng xác định lỗi (Failure Threshold): Mặc định là 3 lần kiểm tra liên tiếp không thành công.
- Có thể liên kết trực tiếp với các cảnh báo CloudWatch Alarm.

### Các loại Bản ghi DNS phổ biến (Record Types)
- **A Record**: Phân giải tên miền thành địa chỉ IPv4.
- **AAAA Record**: Phân giải tên miền thành địa chỉ IPv6.
- **CNAME**: Bí danh trỏ tới một tên miền khác (không áp dụng được cho Tên miền gốc / Zone Apex như `example.com`).
- **Alias Record**: Bản ghi bí danh chuyên biệt của Route 53 (có thể trỏ miễn phí và trực tiếp tới các tài nguyên AWS như ALB, CloudFront, S3 Website, và hỗ trợ cho cả Zone Apex).

## Mạng Phân phối Nội dung Amazon CloudFront
- Dịch vụ **CDN (Content Delivery Network)** toàn cầu của AWS.
- Mạng lưới hơn **400+ Edge Locations** trên toàn thế giới giúp cache nội dung gần người dùng nhất có thể.
- **Nguồn gốc dữ liệu (Origins)**: S3 bucket, Application Load Balancer (ALB), EC2 instance, hoặc bất kỳ HTTP web server tùy biến nào.
- **Thời gian lưu cache (TTL)**: Mặc định là 24 giờ.
- **Giới hạn Địa lý (Geo-restriction)**: Thiết lập Whitelist hoặc Blacklist theo quốc gia truy cập.
- **Signed URLs / Signed Cookies**: Bảo vệ và cấp quyền tạm thời truy cập các nội dung số trả phí hoặc nhạy cảm.
- **Origin Access Control (OAC) / Origin Access Identity (OAI)**: Bắt buộc người dùng chỉ được phép truy cập S3 bucket thông qua CloudFront, chặn hoàn toàn truy cập trực tiếp vào S3.

## Mẹo Nhanh Làm Bài Thi (Quick Exam Tips)
- **VPC**: Tài nguyên cấp Region, mặc định tối đa 5 VPC/Region.
- **Subnet**: Tài nguyên cấp AZ, bị giữ lại 5 địa chỉ IP đầu và cuối.
- **IGW**: 1 IGW duy nhất cho mỗi VPC, phục vụ Internet 2 chiều cho Public Subnet.
- **NAT Gateway**: Đặt trong Public Subnet để cho Private Subnet ra Internet tải gói (chiều đi duy nhất).
- **Security Group**: Stateful, chỉ có luật Allow, cấp độ Instance.
- **NACL**: Stateless, có cả Allow và Deny, cấp độ Subnet, ưu tiên luật theo số thứ tự.
- **VPC Peering**: Không có tính bắc cầu (Non-transitive).
- **Transit Gateway**: Có tính bắc cầu, mô hình Hub-and-Spoke kết nối quy mô lớn.
- **Site-to-Site VPN**: Đường truyền bảo mật mã hóa qua Internet.
- **Direct Connect**: Kết nối vật lý riêng chuyên dụng, không qua Internet, độ trễ ổn định nhất.
- **Route 53**: Nắm chắc 7 chính sách định tuyến và Alias record cho Zone Apex.
- **CloudFront**: CDN tăng tốc, OAC bảo vệ S3 origin.
- **VPC Endpoint**: Gateway Endpoint miễn phí cho S3 & DynamoDB; Interface Endpoint cho các dịch vụ còn lại.
