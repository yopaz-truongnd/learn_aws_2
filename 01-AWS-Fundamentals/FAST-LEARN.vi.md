# ⚡ Học Nhanh - AWS Fundamentals (Fast Learning)

> **Thời gian hoàn thành**: 30–45 phút | **Tỷ trọng đề thi**: ~10% kiến thức nền tảng bắt buộc

---

## 🎯 Các khái niệm bắt buộc phải nhớ (5 phút)

### Hạ tầng toàn cầu AWS - 3 Trụ cột chính
```
REGIONS (Vùng) → AVAILABILITY ZONES (AZs) → EDGE LOCATIONS (Điểm biên)
    30+                 3-6 AZ mỗi Region                    400+
Cô lập hoàn toàn      Các DC độc lập vật lý               Điểm phân phối CDN
```

**Mẹo ghi nhớ: "RAE" = Regions, AZs, Edge**

### Các con số then chốt cần ghi nhớ
- **Regions**: Hơn 30 vùng trên toàn cầu.
- **Số lượng AZ mỗi Region**: Tối thiểu 3 AZs (thường từ 3 đến 6 AZ).
- **Edge Locations**: Hơn 400 điểm (số lượng nhiều nhất, phân bổ toàn cầu).
- **Local Zones**: Phần mở rộng đặt máy chủ gần các đô thị lớn nhằm đạt độ trễ siêu thấp (< 10ms).

---

## 📊 Bảng tra cứu nhanh

### Tiêu chí lựa chọn Region (Quy tắc CPAS)
| Yếu tố | Câu hỏi cần xác định | Ý nghĩa thực tế |
|---|---|---|
| **C**ompliance *(Tuân thủ)* | Dữ liệu có luật yêu cầu lưu trữ trong nước không? | Ưu tiên hàng đầu (Luật an ninh mạng, GDPR). |
| **P**roximity *(Khoảng cách)* | Người dùng cuối tập trung nhiều nhất ở đâu? | Chọn Region gần người dùng nhất để giảm độ trễ (Latency). |
| **A**vailability *(Khả dụng)* | Dịch vụ bạn cần đã có mặt tại Region này chưa? | Không phải Region nào cũng có đủ 100% dịch vụ mới nhất. |
| **S**pending *(Chi phí)* | Bảng giá dịch vụ tại Region này thế nào? | Giá dịch vụ tại mỗi Region khác nhau (ví dụ: us-east-1 thường rẻ nhất). |

### 6 Trụ cột Well-Architected Framework (Quy tắc OSCRPS)
| Trụ cột | Câu hỏi cốt lõi | Mẹo thi nhanh |
|---|---|---|
| **O**perational Excellence *(Vận hành xuất sắc)* | Vận hành và giám sát ra sao? | Tự động hóa mọi tác vụ (IaC, CI/CD, CloudWatch). |
| **S**ecurity *(Bảo mật)* | Bảo vệ dữ liệu như thế nào? | Phòng thủ đa tầng (Defense in depth), Least Privilege, KMS. |
| **C**ost Optimization *(Tối ưu chi phí)* | Giảm thiểu lãng phí chi phí ra sao? | Chỉ trả tiền cho tài nguyên dùng thực tế, dùng RI/Savings Plans. |
| **R**eliability *(Độ tin cậy)* | Phục hồi sau sự cố thế nào? | Luôn triển khai thiết kế **Multi-AZ** và Auto Scaling. |
| **P**erformance Efficiency *(Hiệu quả hiệu năng)* | Chọn cấu hình tài nguyên đúng chưa? | Chọn đúng loại instance phù hợp với workload. |
| **S**ustainability *(Bền vững môi trường)* | Giảm tác động môi trường ra sao? | Tối ưu hóa hiệu suất CPU/RAM, chọn phần cứng Graviton tiết kiệm điện. |

---

## 🔥 Các chủ đề trọng tâm trong đề thi

### 1. Mô hình đồng chịu trách nhiệm bảo mật (Shared Responsibility Model)
```
TRÁCH NHIỆM CỦA AWS (Bảo mật CHO đám mây - Security OF the cloud)
├── An ninh vật lý của Data Center
├── Phần cứng máy chủ và mạng lõi
├── Hạ tầng mạng cơ sở
└── Hypervisor (Phần mềm ảo hóa máy ảo)

TRÁCH NHIỆM CỦA KHÁCH HÀNG (Bảo mật TRONG đám mây - Security IN the cloud)
├── Dữ liệu và mã hóa dữ liệu (KMS)
├── Phân quyền người dùng (IAM Policies)
├── Cập nhật bản vá hệ điều hành (OS Patches trên EC2)
├── Bảo mật mã nguồn và ứng dụng
└── Cấu hình mạng & tường lửa (Security Groups, Network ACLs, Routing)
```

**Khẩu quyết ghi nhớ**: AWS lo PHẦN CỨNG & VẬT LÝ; Bạn lo DỮ LIỆU, PHẦN MỀM & CẤU HÌNH.

### 2. Mô hình tính sẵn sàng cao (High Availability - HA)
```
✅ ĐÚNG: Triển khai ứng dụng trải rộng trên nhiều AZ (Multi-AZ) trong cùng 1 Region.
❌ SAI: Chỉ triển khai trên 1 AZ duy nhất (Single AZ).
❌ SAI: Triển khai nhiều Region chỉ để làm HA (Nhiều Region là dành cho Disaster Recovery - DR, không phải HA cơ bản).
```

### 3. Bảng chọn nhanh công cụ quản trị AWS
| Công cụ | Phù hợp nhất cho | Tình huống bài thi |
|---|---|---|
| **Management Console** | Giao diện trực quan, làm quen, cấu hình thử | Thao tác 1 lần (Ad-hoc tasks). |
| **AWS CLI** | Tự động hóa, viết script lệnh | Thao tác lặp đi lặp lại nhiều lần. |
| **AWS SDK** | Viết trong mã nguồn ứng dụng (Python, Java...) | Lập trình backend tương tác với AWS. |
| **CloudFormation** | Hạ tầng dưới dạng mã (Infrastructure as Code) | Tái tạo nhanh môi trường Dev/Staging/Prod giống hệt nhau. |

---

## 💡 Các tình huống đề thi thực tế (Exam Scenarios)

### Tình huống 1: Giảm độ trễ cho người dùng toàn cầu
- **Đề bài**: Người dùng tại Châu Âu bị trễ cao khi truy cập website chứa video và hình ảnh tĩnh.
- **Giải pháp**: Triển khai S3 lưu trữ gốc + sử dụng **Amazon CloudFront** với mạng lưới Edge Locations toàn cầu để cache nội dung tĩnh gần người dùng Châu Âu.

### Tình huống 2: Đảm bảo độ sẵn sàng cao (High Availability)
- **Đề bài**: Ứng dụng web bắt buộc phải tiếp tục hoạt động bình thường ngay cả khi toàn bộ một trung tâm dữ liệu gặp hỏa hoạn/sập nguồn.
- **Giải pháp**: Triển khai EC2 Auto Scaling và Application Load Balancer trên **nhiều Availability Zones (Multi-AZ)** trong cùng một Region.

### Tình huống 3: Khắc phục thảm họa (Disaster Recovery - DR)
- **Đề bài**: Doanh nghiệp yêu cầu bảo vệ hệ thống trước sự cố sập toàn bộ một Region (mất điện diện rộng cấp vùng).
- **Giải pháp**: Thiết lập sao lưu định kỳ hoặc nhân bản dữ liệu (Cross-Region Replication) sang một **Region địa lý thứ hai**.

### Tình huống 4: Tuân thủ quy định dữ liệu (Data Sovereignty)
- **Đề bài**: Do quy định pháp lý tài chính, hồ sơ y tế không được phép rời khỏi biên giới quốc gia.
- **Giải pháp**: Chỉ lưu trữ và cấu hình Region đặt tại chính quốc gia đó, đồng thời cấu hình SCP chặn triển khai sang các Region khác.

---

## 🎓 Quản trị đa tài khoản với AWS Organizations

```
CẤU TRÚC PHÂN CẤP:
Root (Gốc của Organization)
├── Management Account (Thanh toán hóa đơn, toàn quyền)
├── Production OU (Nhóm tài khoản chạy thật)
│   ├── App Account
│   └── Database Account
└── Development OU (Nhóm tài khoản phát triển)
    └── Dev/Sandbox Accounts
```

### Chính sách kiểm soát dịch vụ (SCPs) - CỰC KỲ QUAN TRỌNG TRONG ĐỀ THI ⭐
```
❌ SCP KHÔNG BAO GIỜ cấp thêm quyền (chỉ dùng để chặn).
✅ SCP đặt ra ranh giới trần quyền hạn tối đa (Guardrails).
❌ SCP KHÔNG tác động lên Management Account.
✅ SCP tác động lên toàn bộ Member Accounts trong OU được áp dụng.
✅ Quyền thực tế được phép = Chính sách IAM VÀ Chính sách SCP đồng thuận cho phép.
```

**Bảng tình huống SCP thường gặp:**
| Yêu cầu của đề bài | Hành động cấu hình SCP |
|---|---|
| Chỉ cho phép dùng một số Region | Dùng hiệu ứng `Deny` với điều kiện `StringNotEquals: aws:RequestedRegion` |
| Bắt buộc mã hóa dữ liệu | Dùng hiệu ứng `Deny` đối với hành động tạo S3/EBS không có cờ encryption |
| Ngăn tài khoản con rời khỏi tổ chức | `Deny` quyền `organizations:LeaveOrganization` |
| Bảo vệ nhật ký kiểm toán hệ thống | `Deny` hành động sửa hoặc xóa CloudTrail (`cloudtrail:DeleteTrail`, `cloudtrail:StopLogging`) |

### So sánh Control Tower vs Organizations
| Đặc điểm | AWS Organizations | AWS Control Tower |
|---|---|---|
| **Cách thiết lập** | Làm thủ công từng bước | Tự động hóa hoàn toàn theo chuẩn Best Practices (trong vài phút) |
| **Rào chắn (Guardrails)** | Tự viết và gán từng file SCP JSON | Có sẵn các bộ Guardrails chuẩn hóa (Bắt buộc & Tùy chọn) |
| **Tạo tài khoản mới** | Tạo thủ công trong Console/CLI | Tự động qua tính năng **Account Factory** |
| **Khi nào chọn** | Cần tùy biến sâu, linh hoạt cao | Cần thiết lập nhanh theo mô hình chuẩn của AWS |

### AWS RAM (Resource Access Manager)
- **Mục đích**: Chia sẻ tài nguyên an toàn giữa các tài khoản AWS mà không cần nhân bản tài nguyên.
- **Tình huống thi phổ biến nhất**: **Chia sẻ Subnet trong VPC**.
  - Tài khoản Network tạo VPC và các Subnet.
  - Dùng RAM chia sẻ Subnet sang các Tài khoản Ứng dụng (App Accounts).
  - Các App Accounts khởi chạy máy ảo EC2 trực tiếp vào Subnet dùng chung này.
- **Lợi ích**: Quản lý mạng tập trung, không bị phân mảnh IP, không phải tốn tiền Peering nhiều VPC.

### Lợi ích của Consolidated Billing (Gộp hóa đơn)
1. **Một hóa đơn thanh toán duy nhất**: Management Account đại diện thanh toán cho tất cả tài khoản.
2. **Chiết khấu theo tổng dung lượng (Volume Discount)**: Gom tổng mức dùng S3, Data Transfer của toàn bộ tài khoản để đạt mốc giá rẻ hơn.
3. **Chia sẻ quyền lợi Reserved Instance (RI)**: Máy ảo RI chưa dùng ở tài khoản A có thể tự động áp dụng giảm giá cho tài khoản B trong cùng Organization.

---

## 📝 Phân biệt dịch vụ Toàn cầu (Global) và Vùng (Regional)

- **Dịch vụ Toàn cầu (Global Services)**: IAM, CloudFront, Route 53, WAF, AWS Organizations. *(Không gắn liền với một Region cụ thể)*.
- **Dịch vụ Vùng (Regional Services)**: EC2, RDS, VPC, Lambda, S3 *(Lưu ý: S3 có tên Bucket là duy nhất toàn cầu nhưng dữ liệu thực tế lưu tại một Region cụ thể)*.

---

## 🎯 Bài tập phản xạ nhanh (Tự kiểm tra)

1. Một Region của AWS có tối thiểu bao nhiêu Availability Zones? ➜ **Đáp án: 3 AZs**
2. Dịch vụ nào phân phối nội dung tĩnh/động với độ trễ thấp toàn cầu? ➜ **Đáp án: Amazon CloudFront (Edge Locations)**
3. Ai chịu trách nhiệm vá lỗi và bảo mật cho lớp ảo hóa Hypervisor? ➜ **Đáp án: AWS**
4. Để đảm bảo tính sẵn sàng cao (High Availability), ta phải triển khai trên nhiều gì? ➜ **Đáp án: Nhiều Availability Zones (Multi-AZ)**
5. IAM là dịch vụ phạm vi Toàn cầu (Global) hay Vùng (Regional)? ➜ **Đáp án: Global**
