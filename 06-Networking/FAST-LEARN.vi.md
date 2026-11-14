# ⚡ Học Nhanh - Mạng và Phân Phối Nội Dung (Networking & Content Delivery)

> **Thời gian hoàn thành**: 75-90 phút | **Trọng số bài thi**: ~20-25%

## 🎯 Các Khái Niệm Bắt Buộc Phải Biết (5 Phút)

### Nền tảng Mạng VPC (VPC-SING)
```
VPC → Virtual Private Cloud (Mạng riêng ảo cách ly của bạn trên AWS)
SUBNETS → Chia nhỏ dải mạng VPC thành các phân đoạn (public/private)
INTERNET GATEWAY → Cổng kết nối ra Internet công cộng (2 chiều)
NAT GATEWAY → Cấp quyền truy cập Internet chiều ra (outbound) cho private subnet
ROUTE TABLES → Bảng quy tắc định tuyến luồng dữ liệu
SECURITY GROUPS → Tường lửa ảo cấp độ máy ảo/instance (stateful - có trạng thái)
NACLS → Tường lửa ảo cấp độ mạng con/subnet (stateless - phi trạng thái)
```

**Mẹo ghi nhớ**: "VPC Secures Internet Networks Globally"

---

## 📊 Bảng Tra Cứu Nhanh

### Ma trận So sánh các Thành phần VPC
| Thành phần | Cấp độ | Cơ chế trạng thái | Thiết lập mặc định | Cho phép / Chặn |
|---|---|---|---|---|
| **Security Group** | Instance (ENI) | Stateful | Chặn toàn bộ inbound | Chỉ có ALLOW (Cho phép) |
| **NACL** | Subnet | Stateless | Cho phép toàn bộ | Cả ALLOW & DENY |
| **Route Table** | Subnet | Không áp dụng | Chỉ định tuyến nội bộ (local) | Chỉ định tuyến (Routes only) |
| **Internet Gateway** | VPC | Không áp dụng | Không có | Mọi traffic Internet 2 chiều |
| **NAT Gateway** | Availability Zone | Không áp dụng | Không có | Chỉ chiều ra (Outbound only) |

### So sánh Security Group vs NACL (Cực kỳ quan trọng trong phòng thi!)
| Đặc điểm | Security Group | NACL |
|---|---|---|
| **Cấp độ áp dụng** | Instance (Card mạng ENI) | Subnet |
| **Loại quy tắc** | Chỉ hỗ trợ ALLOW | Hỗ trợ cả ALLOW và DENY |
| **Trạng thái (State)** | **Stateful**: Chiều phản hồi tự động được thông qua | **Stateless**: Phải mở luật cả 2 chiều Inbound và Outbound |
| **Thứ tự xét luật** | Đánh giá đồng thời toàn bộ các rule | Đánh giá tuần tự theo số thứ tự (Rule number từ bé đến lớn) |
| **Cấu hình mặc định** | Chặn inbound, cho phép toàn bộ outbound | Cho phép toàn bộ inbound và outbound |
| **Liên kết** | Có thể gán nhiều SG cho một instance | Mỗi subnet chỉ liên kết với duy nhất 1 NACL |

**Mẹo nhớ**: *"SG = Stateful Good guy (chỉ có allow), NACL = Stateless Number rules (có cả allow và deny)"*

---

## 🔥 Các Chủ Đề Nóng Thường Gặp Trong Đề Thi

### 1. Dải mạng VPC CIDR Blocks
```
DẢI MẠNG HỢP LỆ: từ /16 đến /28
Ví dụ: 10.0.0.0/16 = 65,536 địa chỉ IP

DẢI ĐỊA CHỈ IP RIÊNG TƯ (Chuẩn RFC 1918)
├── 10.0.0.0/8      (10.0.0.0 - 10.255.255.255)
├── 172.16.0.0/12   (172.16.0.0 - 172.31.255.255)
└── 192.168.0.0/16  (192.168.0.0 - 192.168.255.255)

5 IP BỊ AWS BẢO LƯU TRONG MỖI SUBNET (4 IP đầu + 1 IP cuối)
Ví dụ với subnet 10.0.0.0/24 (tổng 256 IPs):
├── 10.0.0.0   - Network address (Địa chỉ mạng)
├── 10.0.0.1   - VPC router (Router ảo của AWS)
├── 10.0.0.2   - DNS server (AmazonProvidedDNS)
├── 10.0.0.3   - Dành cho các tính năng tương lai của AWS
└── 10.0.0.255 - Broadcast address (AWS bảo lưu)
```

**Số lượng IP khả dụng thực tế** = Tổng số IP theo CIDR - 5  
*(Ví dụ: mạng `/24` có 256 IPs → Khả dụng: 256 - 5 = 251 IPs)*

---

### 2. Public Subnet vs Private Subnet
```
PUBLIC SUBNET
├── Bảng route table có trỏ ra Internet Gateway (0.0.0.0/0 → igw-xxxx)
├── Các EC2 instance được cấp Public IP
├── Ca sử dụng: Web servers công khai, Public Load Balancer
└── Người dùng Internet có thể truy cập trực tiếp

PRIVATE SUBNET
├── KHÔNG có đường trỏ trực tiếp tới Internet Gateway
├── Sử dụng NAT Gateway để kết nối ra ngoài Internet (tải update)
├── Ca sử dụng: Database backend, Application servers xử lý nội bộ
└── Người dùng Internet KHÔNG THỂ truy cập trực tiếp từ bên ngoài
```

**Điểm mấu chốt**: Chính cấu hình trong **Route Table** quyết định một Subnet là Public hay Private!

---

### 3. Bảng Lựa Chọn Kết Nối VPC (VPC Connectivity Options)
| Tùy chọn | Ca sử dụng | Băng thông | Chi phí |
|---|---|---|---|
| **Internet Gateway (IGW)** | Truy cập Internet công cộng 2 chiều | Không giới hạn | Miễn phí |
| **NAT Gateway** | Private Subnet ra Internet (chiều đi) | 45 - 100 Gbps | Có phí theo giờ + dung lượng |
| **VPC Peering** | Kết nối trực tiếp 2 VPC | Không giới hạn băng thông | Rẻ (chỉ tính phí data transfer) |
| **AWS Transit Gateway** | Hub trung tâm kết nối hàng nghìn VPC & On-premises | 50 Gbps trên mỗi attachment | Chi phí vừa phải |
| **Site-to-Site VPN** | Kết nối on-premises với AWS (mã hóa IPsec) | Tối đa 1.25 Gbps mỗi tunnel | Rẻ |
| **AWS Direct Connect** | Đường truyền cáp vật lý chuyên dụng on-premises sang AWS | 1 Gbps đến 100 Gbps | Cao |
| **AWS PrivateLink** | Kết nối riêng tư tới dịch vụ AWS / SaaS khác qua IP nội bộ | 10 Gbps (tự scale lên 100 Gbps) | Tính phí theo giờ + data |

---

### 4. Bảng Tra Cứu Các Chính Sách Định Tuyến Route 53
| Chính sách (Policy) | Ca sử dụng chính | Cơ chế hoạt động |
|---|---|---|
| **Simple Routing** | 1 tài nguyên đơn lẻ | Trả về 1 địa chỉ IP (không hỗ trợ health check) |
| **Weighted Routing** | Phân bổ % traffic, A/B Testing, Blue/Green migration | Phân chia lưu lượng theo tỷ lệ trọng số cấu hình |
| **Latency Routing** | Tối ưu hóa hiệu năng và độ trễ | Định tuyến người dùng tới Region có độ trễ mạng thấp nhất |
| **Failover Routing** | Khắc phục thảm họa (Disaster Recovery: Active-Passive) | Tự động chuyển sang Secondary khi Primary fail health check |
| **Geolocation Routing** | Phục vụ nội dung theo vùng lãnh thổ/ngôn ngữ | Dựa trên vị trí địa lý của người dùng (quốc gia, châu lục) |
| **Geoproximity Routing** | Định tuyến theo khoảng cách địa lý + thiên vị | Dựa trên khoảng cách giữa client và tài nguyên + tham số Bias |
| **Multi-value Answer** | Trả về nhiều IP dự phòng có kiểm tra trạng thái | Trả về ngẫu nhiên tối đa 8 bản ghi IP khỏe mạnh |

---

## 💡 Các Tình Huống Kinh Điển Trong Đề Thi (Common Scenarios)

### Tình huống 1: Máy ảo EC2 không thể kết nối ra ngoài Internet
**Danh sách kiểm tra (Troubleshooting Checklist)**:
1. ✅ Subnet có phải là Public không? (Có route `0.0.0.0/0` trỏ tới `igw-xxxx` không?)
2. ✅ Instance có được gán Public IP hoặc Elastic IP không?
3. ✅ Security Group Outbound rule có cho phép traffic đi ra không?
4. ✅ NACL có cho phép cả Outbound đi ra VÀ Inbound trả về trên dải cổng tạm thời (ephemeral ports 1024-65535) không?

### Tình huống 2: Database trong Private Subnet cần cập nhật phần mềm từ Internet
**Câu hỏi**: Các database trong private subnet cần tải bản vá bảo mật từ Internet mà không được để lộ IP ra ngoài.  
**✅ ĐÁP ÁN ĐÚNG**: Đặt một **NAT Gateway trong Public Subnet**, sau đó cấu hình Route Table của Private Subnet trỏ `0.0.0.0/0` tới NAT Gateway đó.

### Tình huống 3: Kết nối nhiều VPC với nhau theo quy mô lớn
**Câu hỏi**: Công ty có hàng chục VPC cần giao tiếp thông suốt với nhau.  
**❌ SAI**: Tạo hàng trăm kết nối VPC Peering dạng mạng lưới (Full Mesh) vì không có tính bắc cầu và rất khó quản trị.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **AWS Transit Gateway** theo mô hình Hub-and-Spoke.

### Tình huống 4: Kết nối Trung tâm Dữ liệu On-Premises với AWS
**Câu hỏi**: Doanh nghiệp muốn kết nối Data Center với VPC AWS:
- **Cần triển khai nhanh chóng, chi phí thấp, được mã hóa**: Chọn **Site-to-Site VPN**.
- **Cần đường truyền riêng chuyên dụng, băng thông lớn, độ trễ ổn định**: Chọn **AWS Direct Connect**.
- **Mô hình kiến trúc có độ sẵn sàng cao nhất (High Availability / Redundancy)**: Sử dụng **Direct Connect làm đường truyền chính** kết hợp với **Site-to-Site VPN làm đường truyền dự phòng (Backup)**.

### Tình huống 5: Chặn một địa chỉ IP độc hại tấn công hệ thống
**Câu hỏi**: Cần chặn một dải IP cụ thể đang cố gắng thực hiện tấn công Brute-force vào hệ thống.  
**❌ SAI**: Dùng Security Group (Vì SG chỉ hỗ trợ luật ALLOW, không thể tạo luật DENY).  
**✅ ĐÁP ÁN ĐÚNG**: Tạo một luật **DENY trong Network ACL (NACL)** với số thứ tự ưu tiên thấp (nhỏ hơn luật Allow), hoặc sử dụng **AWS WAF**.

### Tình huống 6: Định tuyến người dùng theo quốc gia
**Câu hỏi**: Người dùng tại Châu Âu chuyển về web server Châu Âu, người dùng tại Mỹ chuyển về server tại Mỹ.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **Route 53 Geolocation Routing Policy**.

### Tình huống 7: Cung cấp dịch vụ riêng tư cho khách hàng ở AWS Account khác
**Câu hỏi**: Công ty xây dựng một dịch vụ API SaaS và muốn khách hàng ở các AWS Account khác truy cập an toàn qua mạng nội bộ mà không cần mở ra Internet công cộng.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **AWS PrivateLink (VPC Endpoint Service)**.

---

## 🎓 Kiến Thức Bổ Sung Tốc Hành

### VPC Flow Logs
```
CHỨC NĂNG: Ghi lại thông tin lưu lượng IP đi vào và đi ra khỏi các ENI
NƠI LƯU TRỮ: Amazon CloudWatch Logs hoặc Amazon S3
CẤP ĐỘ THIẾT LẬP: VPC, Subnet, hoặc từng Card mạng ảo ENI
MỤC ĐÍCH: Giám sát, phát hiện bất thường, phân tích sự cố mạng

KHÔNG GHI NHẬN CÁC LOẠI TRAFFIC SAU:
❌ Metadata của máy ảo (169.254.169.254)
❌ Lưu lượng DHCP nội bộ
❌ Lưu lượng truy vấn DNS nội bộ của AWS (AmazonProvidedDNS)
❌ Lưu lượng kích hoạt bản quyền Windows license của AWS
```

### Quy tắc của VPC Peering
- ✅ Có thể Peering xuyên Region (Inter-Region VPC Peering).
- ✅ Có thể Peering xuyên các AWS Account khác nhau.
- ❌ **Không có tính bắc cầu**: Nếu A-B nối nhau và B-C nối nhau, A KHÔNG THỂ nói chuyện với C.
- ❌ **Không được trùng lặp dải IP**: CIDR của 2 VPC kết nối với nhau bắt buộc phải hoàn toàn độc lập.

### Amazon CloudFront - Các Điểm Cốt Lõi
```
BẢN CHẤT: Mạng lưới phân phối nội dung toàn cầu (CDN)
QUY MÔ: Hơn 400+ Edge Locations trên toàn cầu
CÁC CA SỬ DỤNG TIÊU BIỂU:
├── Phân phối nội dung tĩnh từ Amazon S3 (hình ảnh, video, html, css, js)
├── Tăng tốc API và nội dung động
├── Bắt buộc bảo mật HTTPS với chứng chỉ SSL/TLS
└── Chống tấn công từ chối dịch vụ DDoS (tích hợp sẵn AWS Shield Standard)

CÁC LOẠI NGUỒN (ORIGINS):
├── S3 Bucket (lưu file tĩnh)
├── EC2 Instance
├── Application Load Balancer (ALB)
└── Bất kỳ Custom HTTP Web Server nào bên ngoài AWS

BẢO MẬT CLOUDFRONT:
├── OAC (Origin Access Control) / OAI: Buộc người dùng chỉ truy cập S3 qua CDN
├── Signed URLs / Signed Cookies: Cấp quyền xem có thời hạn cho tài khoản trả phí
├── Geo-restriction: Chặn hoặc cho phép theo quốc gia
└── Tích hợp AWS WAF để lọc mã độc SQL Injection, XSS
```

---

## 📝 Các Thông Số Cần Ghi Nhớ Nhanh

### Bảng Quy đổi CIDR Subnet
| CIDR | Tổng số IPs | IPs Khả dụng (Đã trừ 5) | Thường dùng cho |
|---|---|---|---|
| **/28** | 16 | 11 | Subnet rất nhỏ |
| **/27** | 32 | 27 | Subnet nhỏ |
| **/26** | 64 | 59 | Subnet trung bình |
| **/24** | 256 | 251 | **Phổ biến nhất trong thực tế** |
| **/20** | 4,096 | 4,091 | Subnet lớn |
| **/16** | 65,536 | 65,531 | **Kích thước VPC lớn nhất cho phép** |

### So sánh NAT Gateway vs NAT Instance
| Tiêu chí | NAT Gateway | NAT Instance |
|---|---|---|
| **Mức độ quản lý** | AWS quản lý toàn diện (Managed) | Tự cài đặt và quản lý trên EC2 |
| **Độ sẵn sàng (HA)** | Tích hợp sẵn HA trong từng AZ | Phải tự viết script failover |
| **Băng thông** | Lên đến 45 - 100 Gbps | Phụ thuộc vào kích thước EC2 instance |
| **Chi phí** | Đắt hơn | Rẻ hơn |
| **Security Group** | Không cần quản lý | Phải tự cấu hình Security Group |
| **Khuyến nghị thi** | ✅ **Lựa chọn ưu tiên hàng đầu** | ❌ Giải pháp cũ (Legacy) |

### Phân loại VPC Endpoints
```
INTERFACE ENDPOINT (Dựa trên AWS PrivateLink)
├── Tạo một card mạng ENI gắn IP nội bộ vào Subnet
├── Dành cho hầu hết các dịch vụ AWS (EC2, SNS, SQS, CloudWatch, Kinesis...)
├── Tính phí theo giờ hoạt động + dung lượng dữ liệu truyền qua
└── Hỗ trợ cấu hình Security Group để kiểm soát kết nối

GATEWAY ENDPOINT
├── Đích đến được thêm trực tiếp vào Route Table của Subnet
├── CHỈ DÀNH RIÊNG cho 2 dịch vụ: Amazon S3 và Amazon DynamoDB
├── Hoàn toàn MIỄN PHÍ!
└── Luôn là lựa chọn ưu tiên tối ưu chi phí cho S3 & DynamoDB
```

**Mẹo nhớ**: *"Gateway cho S3 & DynamoDB thì Free, Interface cho các dịch vụ khác thì Fee (mất phí)"*

---

### So sánh AWS Global Accelerator vs Amazon CloudFront
| Tiêu chí | Amazon CloudFront | AWS Global Accelerator |
|---|---|---|
| **Mục đích chính** | Cache nội dung tĩnh/động tại Edge | Tối ưu hóa đường truyền mạng bằng 2 địa chỉ Anycast Static IP |
| **Lưu trữ đệm (Caching)** | Có lưu cache tại Edge Locations | **KHÔNG** lưu cache |
| **Giao thức hỗ trợ** | HTTP, HTTPS, WebSocket | Cả TCP và UDP (Game, VoIP, IoT, HTTP...) |
| **Địa chỉ IP người dùng thấy** | Thay đổi liên tục theo DNS | Cố định 2 địa chỉ IP tĩnh toàn cầu |

---

## 🚀 Ôn Tập Nhanh Trong 5 Phút (Quick Review)

### Cây Quyết Định Kiến Trúc Mạng (Networking Decision Tree)
```
1. Cần cho tài nguyên trong Public Subnet kết nối Internet hai chiều?
   → Gắn Internet Gateway (IGW) + Cấp Public IP + Route 0.0.0.0/0 trỏ tới IGW.
   
2. Cần cho tài nguyên trong Private Subnet đi ra ngoài tải file an toàn?
   → Đặt NAT Gateway trong Public Subnet + Route 0.0.0.0/0 trỏ tới NAT Gateway.
   
3. Cần kết nối các VPC với nhau?
   - Chỉ 2 VPC → Chọn VPC Peering.
   - Từ 3 VPC trở lên hoặc nhiều tài khoản → Chọn AWS Transit Gateway.
   
4. Cần kết nối On-Premises vào AWS?
   - Triển khai nhanh, có mã hóa → Chọn Site-to-Site VPN.
   - Băng thông lớn, độ trễ ổn định, riêng tư → Chọn AWS Direct Connect.
   
5. Cần chặn một IP cụ thể?
   → Chọn Network ACL (NACL) với luật DENY hoặc dùng AWS WAF.
   
6. Cần chính sách định tuyến DNS Route 53?
   - Theo khoảng cách độ trễ mạng → Latency-based.
   - Theo quốc gia người dùng → Geolocation.
   - Cho mục đích phục hồi thảm họa → Failover.
```

---

## 🎯 Kiểm Tra Nhanh Trước Khi Làm Đề

1. Mỗi Subnet trong AWS bị bảo lưu bao nhiêu địa chỉ IP? ➜ **5 IP (4 đầu + 1 cuối)**
2. Security Group là Stateful hay Stateless? ➜ **Stateful (Có trạng thái)**
3. Security Group có hỗ trợ luật DENY không? ➜ **Không (Chỉ hỗ trợ ALLOW)**
4. Kích thước CIDR lớn nhất cho phép của một VPC là bao nhiêu? ➜ **/16 (65,536 IPs)**
5. Loại VPC Endpoint nào hoàn toàn miễn phí? ➜ **Gateway Endpoint (S3 & DynamoDB)**
6. VPC Peering có tính chất bắc cầu không? ➜ **Không (Non-transitive)**
7. Muốn NAT có độ sẵn sàng cao (HA) ta phải làm gì? ➜ **Triển khai NAT Gateway ở mỗi AZ**
8. Chính sách định tuyến Route 53 nào dành cho Active-Passive DR? ➜ **Failover Routing Policy**
