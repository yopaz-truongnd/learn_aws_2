# Bộ Đề Luyện Tập Tổng Hợp AWS SAA-C03

> Các câu hỏi luyện tập chuyên sâu cho các phần kiến thức dễ nhầm lẫn và các kịch bản thi thực tế phổ biến

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi luyện tập nguyên bản** được biên soạn cho mục đích học tập. Đây **KHÔNG phải là đề thi thật** và không đại diện cho các câu hỏi lấy từ kỳ thi chứng chỉ của AWS. Tất cả nội dung được xây dựng dựa trên tài liệu công khai của AWS.

## 📋 Danh Mục Chủ Đề
- [Auto Scaling & Sẵn Sàng Cao](#auto-scaling--sẵn-sàng-cao)
- [Lưu Trữ & Quản Trị Dữ Liệu](#lưu-trữ--quản-trị-dữ-liệu)
- [Mạng & Truyền Dẫn](#mạng--truyền-dẫn)
- [Cơ Sở Dữ Liệu](#cơ-sở-dữ-liệu)
- [Serverless & Container](#serverless--container)
- [Bảo Mật & An Toàn](#bảo-mật--an-toàn)
- [Tối Ưu Hóa Chi Phí](#tối-ưu-hóa-chi-phí)
- [Mẫu Thiết Kế Kiến Trúc](#mẫu-thiết-kế-kiến-trúc)

---

## Auto Scaling & Sẵn Sàng Cao

### Câu Hỏi 1
Một Auto Scaling Group (ASG) không phản hồi và không co giãn theo các cảnh báo của CloudWatch Alarm dù cảnh báo đã kích hoạt trạng thái ALARM. Nguyên nhân có khả năng cao nhất là gì?

**Các lựa chọn:**  
A. Cấu hình sai chỉ số CloudWatch Metric  
B. Auto Scaling Group đang nằm trong thời gian chờ hồi phục (Cooldown Period) ✓  
C. Giá trị Minimum Size của ASG là 0  
D. Giá trị Desired Size của ASG là 0  

**Giải thích:** Cooldown Period (mặc định 300 giây) tạm dừng các hành động co giãn tiếp theo để chờ các chỉ số hệ thống và tải của các máy chủ mới ổn định trở lại sau một sự kiện scaling trước đó.

---

### Câu Hỏi 2
Bạn cần bảo trì, nâng cấp phần mềm cho một máy chủ EC2 cụ thể nằm trong Auto Scaling Group mà không muốn máy chủ này nhận thêm lưu lượng người dùng trong lúc bảo trì. Bạn nên làm gì?

**Các lựa chọn:**  
A. Đưa instance vào trạng thái Hibernate (ngủ đông)  
B. Sử dụng bộ hẹn giờ Cooldown Timers  
C. Chuyển instance sang trạng thái Standby, nâng cấp xong thì chuyển lại InService ✓  
D. Sử dụng Lifecycle Hooks  

**Giải thích:** Đưa instance vào trạng thái Standby sẽ tạm thời ngắt kết nối nó khỏi Load Balancer nhưng vẫn giữ instance thuộc quản lý của ASG, đồng thời ASG sẽ không tự động hủy hay thay thế instance này.

---

## Lưu Trữ & Quản Trị Dữ Liệu

### Câu Hỏi 3
Làm cách nào để thiết lập cơ chế WORM (Write Once, Read Many - Ghi một lần, đọc nhiều lần, chống chỉnh sửa/xóa) trên Amazon S3?

**Các lựa chọn:**  
A. Bật tính năng S3 Versioning  
B. Bật tính năng S3 Object Lock ngay tại thời điểm tạo Bucket ✓  
C. Chuyển dữ liệu sang S3 Glacier  
D. Cấu hình S3 Bucket Policy  

**Giải thích:** S3 Object Lock cung cấp mô hình WORM với các khoảng thời gian lưu giữ cố định (Compliance Mode hoặc Governance Mode); tính năng này bắt buộc phải được kích hoạt ngay khi khởi tạo bucket S3.

---

### Câu Hỏi 4
Sau khi xóa một đối tượng S3 trong một bucket không bật Versioning, kết quả trả về ngay sau đó của lệnh gọi `list-objects` sẽ hiển thị ra sao?

**Các lựa chọn:**  
A. Đối tượng vẫn xuất hiện  
B. Đối tượng đã bị xóa hoàn toàn và không còn xuất hiện ✓  
C. Có thể xuất hiện hoặc không tùy thuộc vào tính nhất quán thời điểm đó  
D. Đối tượng xuất hiện với một Delete Marker  

**Giải thích:** Amazon S3 hiện nay cung cấp mô hình nhất quán mạnh mẽ (Strong Read-After-Write Consistency) cho mọi thao tác PUT, LIST và DELETE; ngay sau khi xóa thành công, đối tượng lập tức biến mất khỏi danh sách.

---

## Mạng & Truyền Dẫn

### Câu Hỏi 5
Tính năng nào của Amazon VPC cung cấp kết nối mạng nội bộ hoàn toàn riêng tư tới Amazon S3 và Amazon DynamoDB mà HOÀN TOÀN MIỄN PHÍ?

**Các lựa chọn:**  
A. NAT Gateway  
B. VPC Peering  
C. Gateway Endpoints ✓  
D. Interface Endpoints (AWS PrivateLink)  

**Giải thích:** Gateway Endpoints dành riêng cho S3 và DynamoDB là hoàn toàn miễn phí, hoạt động dựa trên bảng định tuyến (Route Table) của VPC mà không tốn cước phí xử lý dữ liệu.

---

### Câu Hỏi 6
Các yêu cầu gửi tới một Application Load Balancer (ALB) kết nối Internet (Internet-Facing) đều bị lỗi không kết nối được, mặc dù tất cả các máy chủ mục tiêu (targets) đều ở trạng thái Healthy. Nguyên nhân có khả năng cao nhất là gì?

**Các lựa chọn:**  
A. Bảng định tuyến (Route Table) của các Subnet chứa ALB thiếu route trỏ ra Internet Gateway (0.0.0.0/0 → IGW) ✓  
B. Các máy chủ mục tiêu đang nằm trong Public Subnet  
C. ALB không được gắn địa chỉ Elastic IP  
D. Tính năng Cross-Zone Load Balancing đang bị tắt  

**Giải thích:** Một ALB Internet-facing bắt buộc phải được đặt trong các Public Subnet có bảng định tuyến chứa route `0.0.0.0/0` trỏ tới Internet Gateway (IGW).

---

## Cơ Sở Dữ Liệu

### Câu Hỏi 7
Một ứng dụng đọc dữ liệu dày đặc (read-heavy) khiến máy chủ Amazon RDS chính bị quá tải CPU 100%. Những giải pháp nào sau đây giúp mở rộng quy mô phục vụ lưu lượng đọc? (Chọn 3 phương án)

**Các lựa chọn:**  
A. Bổ sung thêm các RDS Read Replicas ✓  
B. Bật tính năng Storage Auto Scaling  
C. Sử dụng Amazon SQS để điều tiết lưu lượng  
D. Triển khai bộ nhớ đệm Amazon ElastiCache phía trước RDS ✓  
E. Phân mảnh dữ liệu (Sharding) trên nhiều RDS instances ✓  
F. Bật tính năng Multi-AZ  

**Giải thích:** Read Replicas (chia sẻ truy vấn đọc), ElastiCache (lưu cache trong RAM) và Sharding (chia tải ngang) là 3 giải pháp tiêu chuẩn giúp giải phóng tải đọc cho máy chủ DB chính. Multi-AZ chỉ dành cho tính sẵn sàng cao, không mở rộng đọc.

---

### Câu Hỏi 8
Triển khai Multi-AZ cho Amazon RDS cung cấp lợi ích cốt lõi nào?

**Các lựa chọn:**  
A. Mở rộng quy mô năng lực đọc dữ liệu  
B. Tự động chuyển đổi dự phòng (Automatic Failover) đảm bảo tính sẵn sàng cao ✓  
C. Khôi phục sau thảm họa xuyên vùng (Cross-Region DR)  
D. Tối ưu hóa cắt giảm chi phí  

**Giải thích:** RDS Multi-AZ duy trì một máy chủ dự phòng (Standby Replica) đồng bộ tại một AZ khác để tự động failover trong 60-120 giây khi có sự cố, máy chủ Standby này không dùng để phục vụ đọc.

---

## Serverless & Container

### Câu Hỏi 9
Một hàm AWS Lambda cần ghi log vào Amazon CloudWatch Logs. Quyền IAM nào là BẮT BUỘC phải có trong Execution Role của Lambda? (Chọn 3 phương án)

**Các lựa chọn:**  
A. `logs:CreateLogGroup` ✓  
B. `logs:GetLogEvents`  
C. `logs:CreateLogStream` ✓  
D. `logs:DescribeLogStreams`  
E. `logs:PutLogEvents` ✓  

**Giải thích:** Để ghi log thành công, runtime của Lambda bắt buộc cần có bộ 3 quyền cơ bản: tạo nhóm log (`CreateLogGroup`), tạo luồng log (`CreateLogStream`) và ghi các sự kiện log vào luồng (`PutLogEvents`).

---

### Câu Hỏi 10
Chế độ mạng (Network Mode) nào trong Amazon ECS cung cấp khả năng gán Security Group riêng cho từng ECS Task cụ thể?

**Các lựa chọn:**  
A. Host  
B. Bridge  
C. awsvpc ✓  
D. Default  

**Giải thích:** Chế độ `awsvpc` cấp cho mỗi task một card mạng ảo riêng biệt (Elastic Network Interface - ENI) kèm địa chỉ IP riêng trong VPC, cho phép áp dụng Security Group độc lập ở cấp độ từng Task.

---

## Bảo Mật & An Toàn

### Câu Hỏi 11
Làm thế nào để giới hạn quyền truy cập vào một S3 Bucket chỉ dành riêng cho một số IAM Roles cụ thể một cách an toàn nhất?

**Các lựa chọn:**  
A. Dùng Bucket Policy với quy tắc Deny rõ ràng cho tất cả ngoại trừ các Role được liệt kê  
B. Dùng Bucket Policy từ chối tất cả User ngoại trừ các User được liệt kê  
C. Cấu hình Bucket Policy chỉ cấp phép cho các IAM Role cụ thể; người dùng muốn truy cập phải thực hiện Assume Role ✓  
D. Dùng Bucket Policy kết hợp phần tử NotPrincipal  

**Giải thích:** Cấp quyền trực tiếp trên Bucket Policy cho IAM Role cụ thể, sau đó yêu cầu người dùng xác thực và tạm thời chuyển đổi quyền (Assume Role) qua AWS STS để lấy phiên làm việc ngắn hạn có quyền truy cập.

---

### Câu Hỏi 12
Amazon CloudFront đang phân phối nội dung bảo mật từ S3. Bạn cần cấp quyền truy cập tạm thời cho người dùng hợp lệ để họ có thể xem đồng thời NHIỀU tệp tin riêng tư khác nhau. Giải pháp nào là tốt nhất?

**Các lựa chọn:**  
A. S3 Pre-signed URLs  
B. CloudFront Signed URLs  
C. CloudFront Signed Cookies ✓  
D. CloudFront Geo Restrictions  

**Giải thích:** CloudFront Signed Cookies cho phép cấp quyền truy cập tới nhiều tệp tin (hoặc toàn bộ thư mục nội dung) cùng một lúc mà không cần phải thay đổi cấu trúc đường dẫn URL trên ứng dụng web.

---

## Tối Ưu Hóa Chi Phí

### Câu Hỏi 13
Những dịch vụ hoặc công cụ nào sau đây giúp phát hiện các máy chủ EC2 đang hoạt động dưới công suất (underutilized) để tối ưu chi phí? (Chọn 2 phương án)

**Các lựa chọn:**  
A. Amazon CloudWatch (phân tích chỉ số CPU/Memory) ✓  
B. Amazon SNS  
C. AWS Trusted Advisor (hạng mục Cost Optimization) ✓  
D. AWS CloudTrail  
E. AWS Config  

**Giải thích:** CloudWatch cung cấp số liệu giám sát phần cứng thực tế và AWS Trusted Advisor tự động phân tích để đưa ra danh sách các máy chủ EC2 nhàn rỗi hoặc quá dư thừa cấu hình.

---

### Câu Hỏi 14
Phương án kết nối mạng nào mang lại HIỆU QUẢ CHI PHÍ CAO NHẤT cho một nhóm nhà thầu quy mô nhỏ kết nối từ xa vào các cơ sở dữ liệu nằm trong VPC?

**Các lựa chọn:**  
A. AWS Client VPN ✓  
B. AWS Direct Connect  
C. Site-to-Site VPN nối tới Virtual Private Gateway (VGW)  
D. Site-to-Site VPN nối tới AWS Transit Gateway  

**Giải thích:** AWS Client VPN là dịch vụ VPN dạng máy khách (Client-to-Site) được quản lý toàn diện, hỗ trợ xác thực người dùng linh hoạt, thiết lập nhanh chóng và tính phí theo giờ sử dụng thực tế của từng kết nối.

---

## Mẫu Thiết Kế Kiến Trúc

### Câu Hỏi 15
Một pipeline xử lý video serverless cần trực quan hóa toàn bộ quy trình làm việc nhiều bước, hỗ trợ xử lý lỗi, phân nhánh logic và điều phối các hàng đợi ưu tiên. Kiến trúc nào là PHÙ HỢP NHẤT?

**Các lựa chọn:**  
A. S3 → Lambda → SQS → DynamoDB  
B. S3 → Lambda → SWF → DynamoDB  
C. S3 → Lambda → Code xử lý tự viết → DynamoDB  
D. S3 → Lambda → AWS Step Functions → DynamoDB ✓  

**Giải thích:** AWS Step Functions cung cấp khả năng điều phối serverless trực quan dựa trên máy trạng thái (state machines), tích hợp sẵn bắt lỗi (try/catch), tự động thử lại (retry) và phân nhánh công việc phức tạp.

---

*Hãy ôn luyện kỹ lưỡng các kịch bản trên cho tới khi bạn có thể tự tin giải thích rõ ràng lý do đúng/sai của từng đáp án!*
