# Storage Services - Bộ Câu Hỏi Ôn Luyện (Practice Questions)

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi tự biên soạn** phục vụ mục đích học tập và ôn thi dựa trên tài liệu chính thức của AWS. Đây **KHÔNG PHẢI là đề thi lộ (exam dumps)** từ kỳ thi chứng chỉ chính thức của AWS.

## Bộ câu hỏi chuẩn format thi SAA-C03

---

### Câu hỏi 1
Một công ty cần lưu trữ dữ liệu được truy cập thường xuyên (frequently accessed) với độ trễ thấp nhất tính bằng mili-giây và băng thông thông lượng cao nhất. Chi phí không phải là yếu tố ưu tiên hàng đầu. Hạng lưu trữ S3 nào sau đây nên được lựa chọn?

A. S3 Standard  
B. S3 Intelligent-Tiering  
C. S3 Standard-IA  
D. S3 One Zone-IA  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **S3 Standard** được thiết kế chuyên biệt cho dữ liệu "nóng" thường xuyên truy xuất:
  - Độ trễ tính bằng mili-giây.
  - Băng thông cao.
  - Độ sẵn sàng 99.99% và độ bền bỉ 11 số 9 (99.999999999%).
  - Không tính phí phạt khi lấy dữ liệu (No retrieval fee).

**Tài liệu tham khảo:** S3 Storage Classes, S3 Standard
</details>

---

### Câu hỏi 2
Một doanh nghiệp lưu trữ dữ liệu ít khi dùng đến trong hạng lưu trữ S3 Standard-IA. Khi phát sinh nghiệp vụ khẩn cấp, họ cần truy cập dữ liệu này ngay lập tức. Thời gian lấy dữ liệu (Retrieval Time) là bao lâu?

A. 12 giờ  
B. 3 đến 5 giờ  
C. 1 đến 5 phút  
D. Vài mili-giây (Ngay lập tức)  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: D**

**Giải thích:**
- Chữ **"IA"** trong S3 Standard-IA viết tắt của *Infrequent Access* (Ít truy cập) chứ **KHÔNG PHẢI** là truy cập chậm.
- Tốc độ lấy dữ liệu của Standard-IA nhanh tương đương S3 Standard (tính bằng mili-giây). Tuy nhiên, bạn sẽ phải trả thêm một khoản phí lấy dữ liệu (Retrieval Fee tính theo GB).
- S3 Glacier Flexible mới mất từ vài phút đến vài giờ; S3 Glacier Deep Archive mất từ 12 đến 48 giờ.

**Tài liệu tham khảo:** S3 Standard-IA, S3 Retrieval Times
</details>

---

### Câu hỏi 3
Một công ty tài chính cần lưu trữ hồ sơ kiểm toán bắt buộc phải giữ lại trong vòng 7 năm theo quy định pháp lý, và trung bình mỗi năm chỉ cần truy xuất 1 hoặc 2 lần. Yếu tố tối ưu hóa chi phí là quan trọng nhất. Giải pháp lưu trữ nào có CHI PHÍ THẤP NHẤT?

A. S3 Standard  
B. S3 Glacier Flexible Retrieval  
C. S3 Glacier Deep Archive  
D. S3 Intelligent-Tiering  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **S3 Glacier Deep Archive** là hạng lưu trữ có chi phí rẻ nhất trên toàn bộ hệ thống AWS (khoảng $0.00099/GB/tháng, rẻ hơn gần 23 lần so với S3 Standard).
- Thời gian lấy dữ liệu từ 12 đến 48 giờ hoàn toàn chấp nhận được cho dữ liệu lưu trữ tuân thủ pháp lý nhiều năm và hiếm khi đọc lại.

**Tài liệu tham khảo:** S3 Glacier Deep Archive, Archive Storage
</details>

---

### Câu hỏi 4
Một ứng dụng web phục vụ nội dung tĩnh (ảnh, CSS, JavaScript) cho người dùng trên toàn thế giới từ một S3 bucket. Cách tiếp cận nào là TỐT NHẤT để cải thiện hiệu năng và giảm độ trễ cho người dùng toàn cầu?

A. Bật tính năng S3 Transfer Acceleration  
B. Sử dụng Amazon CloudFront với S3 bucket làm máy chủ nguồn (Origin)  
C. Bật tính năng S3 Cross-Region Replication sang tất cả các Region  
D. Sử dụng hạng lưu trữ S3 Standard  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon CloudFront** là mạng phân phối nội dung (CDN) toàn cầu của AWS với hơn 400 Edge Locations.
- CloudFront sẽ lưu bộ nhớ đệm (cache) nội dung tĩnh ngay tại các điểm biên gần người dùng nhất, giúp giảm độ trễ tải trang về gần 0, đồng thời giảm tải cho S3 bucket gốc.
- S3 Transfer Acceleration chỉ dùng để tăng tốc độ tải file LÊN (upload) S3, không dùng để phân phối tải về (download) cho người dùng web.

**Tài liệu tham khảo:** Amazon CloudFront, S3 with CloudFront
</details>

---

### Câu hỏi 5
Một máy ảo EC2 chạy hệ quản trị cơ sở dữ liệu đòi hỏi tốc độ đọc/ghi khối lượng lớn với chỉ số IOPS cao và luôn ổn định (consistent high IOPS). Loại ổ cứng nào sau đây nên được sử dụng?

A. Instance Store  
B. EBS General Purpose SSD (gp3)  
C. EBS Provisioned IOPS SSD (io2)  
D. Amazon EFS  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **EBS Provisioned IOPS SSD (io2 / io2 Block Express)** được thiết kế chuyên biệt cho các cơ sở dữ liệu quan hệ tối quan trọng đòi hỏi hiệu năng IOPS cực cao (lên tới 64.000–256.000 IOPS) và độ trễ dưới 1 mili-giây.
- gp3 chỉ hỗ trợ tối đa 16.000 IOPS.
- Instance Store tuy nhanh nhưng là bộ nhớ tạm thời (mất sạch dữ liệu khi tắt máy ảo), không thể dùng làm ổ đĩa chính lưu Database bền vững.

**Tài liệu tham khảo:** EBS Volume Types, Provisioned IOPS
</details>

---

### Câu hỏi 6
Một ứng dụng yêu cầu hệ thống tệp lưu trữ dùng chung cho phép hàng trăm máy ảo EC2 trải rộng trên nhiều Availability Zones cùng truy cập đọc và ghi đồng thời thông qua giao thức mạng NFS. Dịch vụ nào nên được lựa chọn?

A. Amazon EBS  
B. Amazon S3  
C. Amazon EFS  
D. Instance Store  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **Amazon EFS (Elastic File System)** là hệ thống tệp mạng chia sẻ chuẩn **NFS v4.1**, hỗ trợ tính năng **Multi-AZ** sẵn sàng cao và cho phép hàng ngàn máy ảo Linux mount đồng thời vào cùng một thư mục.
- EBS thông thường chỉ gắn được vào 1 máy ảo duy nhất trong 1 AZ duy nhất.

**Tài liệu tham khảo:** Amazon EFS, Shared File Storage
</details>

---

### Câu hỏi 7
Một doanh nghiệp muốn tự động chuyển các đối tượng trong S3 sang các hạng lưu trữ rẻ hơn dựa trên tần suất truy cập thực tế của người dùng, mà không muốn phải tự viết mã hoặc thiết lập quy tắc số ngày cố định thủ công. Dịch vụ/tính năng nào nên được sử dụng?

A. S3 Lifecycle Policies  
B. S3 Intelligent-Tiering  
C. Viết script tự động chạy định kỳ  
D. Sử dụng hàm AWS Lambda  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **S3 Intelligent-Tiering** là hạng lưu trữ tự động hóa hoàn toàn dựa trên hành vi truy cập của người dùng. Nó tự động chuyển các file không có lượt đọc sau 30 ngày xuống tầng Infrequent Access, sau 90 ngày xuống Archive Instant Access... và nếu có người truy cập lại, nó tự động đưa về Frequent Access mà không tính phí phạt lấy dữ liệu.

**Tài liệu tham khảo:** S3 Intelligent-Tiering, Automatic Cost Optimization
</details>

---

### Câu hỏi 8
Một công ty cần đảm bảo dữ liệu trong S3 được mã hóa ở trạng thái lưu trữ (Encryption at rest) và muốn AWS tự động đảm nhận toàn bộ việc quản lý và xoay vòng khóa mã hóa một cách đơn giản và miễn phí nhất. Phương thức mã hóa nào nên được chọn?

A. SSE-C (Khóa do khách hàng tự cung cấp)  
B. SSE-S3 (Khóa do S3 tự quản lý)  
C. SSE-KMS (Khóa quản lý qua dịch vụ AWS KMS)  
D. Mã hóa phía máy khách (Client-Side Encryption)  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **SSE-S3 (Server-Side Encryption with Amazon S3-Managed Keys)** sử dụng thuật toán mã hóa AES-256 mạnh mẽ. Toàn bộ việc tạo khóa, quản lý khóa và giải mã đều do AWS tự động thực hiện hoàn toàn miễn phí và không đòi hỏi cấu hình bổ sung nào.
- Nếu đề bài yêu cầu "Có nhật ký kiểm toán ai đã dùng khóa qua CloudTrail" thì mới chọn SSE-KMS.

**Tài liệu tham khảo:** S3 Encryption, SSE-S3, SSE-KMS
</details>

---

### Câu hỏi 9
Một công ty cần tự động sao chép các file tải lên S3 từ Region `us-east-1` sang Region `eu-west-1` để phục vụ chiến lược khắc phục thảm họa (Disaster Recovery). Tính năng nào cần được kích hoạt?

A. S3 Versioning  
B. S3 Cross-Region Replication (CRR)  
C. S3 Same-Region Replication (SRR)  
D. S3 Transfer Acceleration  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **S3 Cross-Region Replication (CRR)** là tính năng tự động sao chép bất đồng bộ các đối tượng sang một S3 bucket nằm ở một Region khác.
- Lưu ý: Điều kiện tiên quyết để bật CRR là **cả bucket nguồn và bucket đích đều phải kích hoạt tính năng S3 Versioning**.

**Tài liệu tham khảo:** S3 Cross-Region Replication, Disaster Recovery
</details>

---

### Câu hỏi 10
Một ứng dụng xử lý dữ liệu phát sinh hàng trăm gigabyte dữ liệu tạm thời (scratch/temporary data) trong quá trình tính toán. Dữ liệu này đòi hỏi tốc độ đọc ghi IOPS tối đa và hoàn toàn có thể tạo lại được nếu máy ảo bị khởi động lại. Loại lưu trữ nào là LỰA CHỌN TỐT NHẤT?

A. EBS General Purpose SSD (gp3)  
B. EBS Provisioned IOPS SSD (io2)  
C. EC2 Instance Store  
D. Amazon EFS  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **EC2 Instance Store** là các ổ cứng vật lý gắn trực tiếp vào máy chủ vật lý chứa máy ảo.
- Tốc độ đọc/ghi IOPS cực cao (hàng triệu IOPS), độ trễ thấp nhất và không tốn thêm chi phí riêng ngoài tiền thuê máy ảo.
- Nhược điểm là dữ liệu sẽ bị mất sạch khi Stop/Terminate máy ảo, hoàn toàn phù hợp với dữ liệu tạm thời (temporary/cache).

**Tài liệu tham khảo:** EC2 Instance Store, Ephemeral Storage
</details>

---

### Câu hỏi 11
Một công ty muốn đảm bảo rằng nếu một nhân viên vô tình xóa mất một file trong S3 bucket thì file đó vẫn có thể khôi phục lại được trong vòng 30 ngày. Tính năng nào bắt buộc phải bật?

A. S3 Lifecycle Policies  
B. S3 Versioning  
C. S3 Object Lock  
D. MFA Delete  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Khi bật **S3 Versioning**, hành động xóa một file sẽ không thực sự xóa dữ liệu vật lý mà chỉ gắn thêm một thẻ đánh dấu xóa gọi là **Delete Marker**. Bất kỳ lúc nào bạn cũng có thể gỡ bỏ Delete Marker này để khôi phục lại phiên bản trước đó của file.

**Tài liệu tham khảo:** S3 Versioning, Data Protection
</details>

---

### Câu hỏi 12
Một ứng dụng chạy trên cụm máy chủ Windows Server trên EC2 cần một ổ đĩa chia sẻ mạng dùng chung hỗ trợ đầy đủ giao thức SMB và tích hợp với Microsoft Active Directory. Dịch vụ nào nên được lựa chọn?

A. Amazon EFS  
B. Amazon FSx for Windows File Server  
C. Amazon EBS  
D. Amazon S3  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon FSx for Windows File Server** được xây dựng trên nền tảng Windows Server gốc, hỗ trợ giao thức SMB (Server Message Block), danh sách kiểm soát quyền truy cập NTFS và tích hợp sâu với Microsoft Active Directory.
- Amazon EFS chỉ dùng cho máy ảo Linux qua giao thức NFS, không hỗ trợ Windows.

**Tài liệu tham khảo:** Amazon FSx for Windows, SMB File Shares
</details>

---

### Câu hỏi 13
Một dự án nghiên cứu trí tuệ nhân tạo (Machine Learning) cần xử lý khối lượng dữ liệu khổng lồ hàng Petabyte được lưu trong S3, đòi hỏi một hệ thống tệp có khả năng cung cấp băng thông đọc cực lớn lên tới hàng trăm GB/giây với độ trễ dưới mili-giây. Dịch vụ lưu trữ nào phù hợp nhất?

A. Amazon S3 Standard đơn lẻ  
B. Amazon EFS  
C. Amazon FSx for Lustre  
D. Amazon EBS gp3  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **Amazon FSx for Lustre** là hệ thống tệp chuyên biệt dành cho điện toán hiệu năng cao (HPC) và Machine Learning. Nó tích hợp trực tiếp với Amazon S3, tự động nạp dữ liệu từ S3 vào cụm tính toán và cung cấp băng thông truyền tải lên tới hàng trăm GB/giây và hàng triệu IOPS.

**Tài liệu tham khảo:** Amazon FSx for Lustre, HPC Storage
</details>

---

### Câu hỏi 14
Một công ty muốn tự động chuyển các bản sao lưu ảnh chụp ổ cứng (EBS Snapshots) ít khi dùng đến sau 90 ngày sang một tầng lưu trữ giá rẻ hơn để tiết kiệm tới 75% chi phí lưu trữ snapshot. Tính năng nào nên được sử dụng?

A. S3 Lifecycle Policies  
B. EBS Snapshot Archive  
C. Chuyển sang EBS Cold HDD (sc1)  
D. Chuyển thủ công sang Amazon Glacier  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **EBS Snapshot Archive** là tầng lưu trữ chi phí thấp dành riêng cho các bản sao lưu EBS snapshot được lưu giữ trên 90 ngày và hiếm khi cần khôi phục, giúp tiết kiệm tới 75% chi phí lưu trữ snapshot tiêu chuẩn.

**Tài liệu tham khảo:** EBS Snapshots, Snapshot Archive
</details>

---

### Câu hỏi 15
Một ứng dụng tải ảnh lên S3 thường xuyên và hệ thống cần kích hoạt ngay một tiến trình xử lý ảnh bằng Lambda ngay khoảnh khắc một file ảnh mới vừa được ghi thành công vào bucket. Tính năng nào của S3 cần được cấu hình?

A. S3 Event Notifications  
B. CloudWatch Logs  
C. AWS Config  
D. AWS CloudTrail  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- **S3 Event Notifications** cho phép bucket gửi thông báo sự kiện gần như thời gian thực (near real-time) khi có sự kiện `s3:ObjectCreated:*` xảy ra, tự động kích hoạt trực tiếp các dịch vụ đích như AWS Lambda, Amazon SQS hoặc Amazon SNS.

**Tài liệu tham khảo:** S3 Event Notifications, Event-Driven Architecture
</details>

---

### Câu hỏi 16
Một tổ chức y tế cần lưu trữ hồ sơ bệnh án trong S3 và luật pháp yêu cầu dữ liệu này tuyệt đối KHÔNG ĐƯỢC PHÉP bị xóa hoặc ghi đè bởi bất kỳ ai (kể cả tài khoản Root của tài khoản AWS) trong thời gian bắt buộc là 5 năm. Tính năng nào đáp ứng được yêu cầu này?

A. S3 Versioning đơn thuần  
B. S3 Object Lock ở chế độ Compliance Mode  
C. MFA Delete  
D. S3 Lifecycle Policies  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **S3 Object Lock** hỗ trợ mô hình lưu trữ WORM (Write Once, Read Many).
- Khi bật ở chế độ **Compliance Mode**, trong suốt khoảng thời gian lưu giữ (Retention Period), không một người dùng nào (kể cả tài khoản Root của AWS) có thể xóa hoặc sửa đổi đối tượng.
- Chế độ Governance Mode thì tài khoản có quyền đặc biệt vẫn có thể gỡ bỏ được.

**Tài liệu tham khảo:** S3 Object Lock, WORM Compliance
</details>

---

### Câu hỏi 17
Một ứng dụng cần tải các tệp video dung lượng rất lớn (trên 100 GB) lên Amazon S3 với tốc độ tối ưu và khả năng chịu lỗi đường truyền mạng tốt nhất. Kỹ thuật tải lên nào nên được sử dụng?

A. Lệnh Single PUT API thông thường  
B. S3 Multipart Upload  
C. S3 Transfer Acceleration đơn lẻ  
D. AWS DataSync  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **S3 Multipart Upload** chia tệp tin lớn thành nhiều phần nhỏ (parts) để tải lên song song. Nếu một phần bị lỗi mạng thì chỉ cần tải lại phần đó mà không phải tải lại toàn bộ 100 GB từ đầu.
- Quy định kỹ thuật của AWS: Multipart Upload là **bắt buộc** đối với các file trên 5 GB và **khuyến nghị** với file trên 100 MB.

**Tài liệu tham khảo:** S3 Multipart Upload, Large File Uploads
</details>

---

### Câu hỏi 18
Một công ty muốn các máy ảo EC2 nằm trong Subnet riêng tư (Private Subnet) có thể đọc và ghi dữ liệu trực tiếp vào Amazon S3 mà không cần cấp phát Internet Gateway, NAT Gateway và không để dữ liệu đi qua mạng Internet công cộng. Cần cấu hình thành phần nào?

A. Kết nối VPN Connection  
B. AWS Direct Connect  
C. VPC Gateway Endpoint cho S3  
D. VPC Peering  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **VPC Gateway Endpoint cho S3** cho phép tạo một tuyến đường nội bộ an toàn đi thẳng từ VPC tới S3 qua mạng trục của AWS, hoàn toàn **miễn phí** và không cần thiết bị NAT Gateway hay kết nối Internet công cộng.

**Tài liệu tham khảo:** VPC Endpoints, S3 Gateway Endpoint, Private Connectivity
</details>

---

### Câu hỏi 19
Một tệp sao lưu dữ liệu cơ sở dữ liệu quan trọng được lưu trong S3. Công ty muốn bảo vệ bản sao lưu này khỏi các rủi ro bị xóa nhầm hoặc ghi đè do lỗi ứng dụng và có thể khôi phục lại phiên bản cũ ngay lập tức. Tính năng nào nên được bật?

A. S3 Transfer Acceleration  
B. S3 Versioning  
C. S3 Cross-Region Replication  
D. S3 Direct Retrieval  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **S3 Versioning** tự động lưu lại toàn bộ lịch sử các phiên bản của file sao lưu mỗi khi có thao tác ghi đè hoặc xóa, giúp bạn dễ dàng quay ngược lại phiên bản trước đó chỉ bằng vài thao tác.

**Tài liệu tham khảo:** S3 for Backups, Versioning, Backup Strategies
</details>

---

### Câu hỏi 20
Một công ty lưu trữ dữ liệu tại hạng S3 Standard. Họ muốn tự động hóa quy trình: Các file sau 30 ngày không có truy cập sẽ được chuyển sang S3 Standard-IA, và sau 90 ngày sẽ được chuyển sang S3 Glacier để tiết kiệm chi phí. Cơ chế nào cho phép thực hiện việc này mà không cần viết code?

A. S3 Intelligent-Tiering  
B. S3 Lifecycle Policies  
C. Viết hàm AWS Lambda  
D. Di chuyển thủ công  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **S3 Lifecycle Policies (Chính sách vòng đời)** là tính năng cấu hình quy tắc tự động hóa việc dịch chuyển đối tượng (Transition) giữa các hạng lưu trữ S3 dựa trên mốc thời gian xác định (ví dụ: 30 ngày, 90 ngày) hoàn toàn tự động và không cần viết bất kỳ dòng mã nào.

**Tài liệu tham khảo:** S3 Lifecycle Policies, Storage Class Transitions
</details>
