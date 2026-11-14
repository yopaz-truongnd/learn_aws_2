# Dịch vụ Di Chuyển và Truyền Tải (Migration & Transfer) - Câu hỏi luyện tập (Practice Questions)

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi luyện tập nguyên bản** được biên soạn cho mục đích học tập dựa trên tài liệu chính thức của AWS. Đây **KHÔNG PHẢI là đề thi thật** trích xuất từ kỳ thi chứng chỉ AWS.

## Câu hỏi Chuẩn Đề thi (SAA-C03)

---

### Câu hỏi 1
Một công ty muốn di chuyển một ứng dụng on-premises quy mô lớn lên AWS một cách nhanh chóng với ít sự thay đổi về mã nguồn nhất có thể. Ứng dụng hiện đang chạy trên các máy ảo (VMs) và bắt buộc phải vận hành thông suốt trên AWS trong vòng 2 tuần tới. Chiến lược di chuyển nào nên được áp dụng?

A. Tái cấu trúc ứng dụng (Refactor) để chuyển sang dùng AWS Lambda và DynamoDB  
B. Nâng và Chuyển nguyên trạng (Rehost / Lift and Shift) sử dụng AWS Application Migration Service (MGN)  
C. Mua giải pháp phần mềm mới (Repurchase) bằng cách chuyển sang một dịch vụ SaaS  
D. Đổi nền tảng (Replatform) bằng cách đóng gói ứng dụng vào container chạy trên Amazon ECS  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Rehost ("Lift-and-Shift")** là chiến lược di chuyển nhanh nhất và ít rủi ro nhất.
- **AWS Application Migration Service (MGN)** tự động hóa việc sao chép từng khối ổ đĩa của các máy ảo on-premises sang các Amazon EC2 instances mà không yêu cầu sửa đổi mã nguồn ứng dụng hay hệ điều hành, đáp ứng hoàn hảo thời hạn gấp gáp 2 tuần.
- Refactor đòi hỏi nhiều tháng phát triển lại; Repurchase đòi hỏi tìm kiếm và làm quen sản phẩm mới; Replatform đòi hỏi công sức đóng gói container và tinh chỉnh cấu hình.

**Tài liệu tham khảo:** 6 R's of Migration, AWS Application Migration Service
</details>

---

### Câu hỏi 2
Một Solutions Architect cần di chuyển 50 TB dữ liệu từ một máy chủ tệp tin NFS on-premises lên Amazon S3. Doanh nghiệp chỉ có đường truyền kết nối Internet với băng thông khiêm tốn là 100 Mbps. Dịch vụ AWS nào là THÍCH HỢP NHẤT?

A. AWS DataSync  
B. AWS Snowball Edge  
C. AWS Direct Connect  
D. AWS Transfer Family  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Với 50 TB dữ liệu trên đường truyền 100 Mbps:
  $$\text{Thời gian} = \frac{50 \times 10^{12} \times 8 \text{ bits}}{100 \times 10^6 \text{ bps}} = 4,000,000 \text{ giây} \approx 46.3 \text{ ngày liên tục!}$$
- Việc truyền tải qua mạng Internet sẽ chiếm trọn băng thông doanh nghiệp suốt 1.5 tháng và rất dễ gián đoạn.
- Sử dụng thiết bị phần cứng vật lý **AWS Snowball Edge (dung lượng 80 TB)** chép dữ liệu nội bộ mạng LAN với tốc độ cao rồi gửi qua dịch vụ bưu điện chỉ mất tổng cộng khoảng **1 tuần**.
- Direct Connect mất vài tháng để đăng ký và kéo cáp, không phù hợp cho việc di chuyển dữ liệu một lần.

**Tài liệu tham khảo:** AWS Snowball, Data Transfer Services
</details>

---

### Câu hỏi 3
Một công ty muốn di chuyển một cơ sở dữ liệu Oracle on-premises sang Amazon Aurora PostgreSQL. Cấu trúc bảng (schemas) và các hàm thủ tục (stored procedures) cần phải được chuyển đổi để tương thích với engine mới. Cần kết hợp những dịch vụ/công cụ nào?

A. Chỉ sử dụng AWS DMS  
B. Chỉ sử dụng AWS Schema Conversion Tool (SCT)  
C. Dùng AWS SCT để chuyển đổi Schema, sau đó dùng AWS DMS để di chuyển dữ liệu  
D. Dùng AWS DataSync để truyền tải database  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Đây là bài toán di chuyển cơ sở dữ liệu **khác loại (Heterogeneous Migration)**: Oracle (thương mại) sang PostgreSQL (mã nguồn mở).
- **AWS Schema Conversion Tool (SCT)**: Tự động phân tích, chuyển đổi cấu trúc bảng, views, stored procedures và trigger từ cú pháp Oracle PL/SQL sang cú pháp PostgreSQL.
- **AWS Database Migration Service (DMS)**: Sau khi schema đã được nạp vào database đích, DMS sẽ chịu trách nhiệm bốc dỡ dữ liệu (Data) và sao chép liên tục để đảm bảo hệ thống không bị gián đoạn (Zero-downtime).
- Tự bản thân DMS không thể tự biên dịch lại các stored procedure khác cú pháp.

**Tài liệu tham khảo:** AWS DMS, Schema Conversion Tool, Heterogeneous Migration
</details>

---

### Câu hỏi 4
Một công ty cần liên tục sao chép dữ liệu (Continuous Replication) từ một cơ sở dữ liệu MySQL on-premises sang Amazon RDS for MySQL để phục vụ phân tích báo cáo. Database nguồn vẫn phải hoạt động bình thường liên tục. Dịch vụ AWS nào nên được sử dụng?

A. AWS DataSync  
B. AWS Database Migration Service (DMS) với tính năng CDC  
C. AWS Snowball Edge  
D. Amazon S3 Transfer Acceleration  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS DMS** hỗ trợ tính năng **CDC (Change Data Capture)** giúp đọc các transaction logs (binlog) của MySQL nguồn và sao chép các thay đổi (Insert, Update, Delete) theo thời gian thực sang database đích trên RDS.
- Database nguồn vẫn hoàn toàn trực tuyến và phục vụ khách hàng bình thường trong suốt quá trình đồng bộ.
- DataSync dành cho file system, không dùng cho transaction database.

**Tài liệu tham khảo:** AWS DMS, Change Data Capture, Database Replication
</details>

---

### Câu hỏi 5
Một Solutions Architect cần thiết lập lịch trình tự động chuyển dữ liệu hàng ngày giữa một hệ thống tệp tin Amazon EFS tại Region `us-east-1` và một bucket Amazon S3 tại Region `us-west-2`. Dịch vụ nào cung cấp khả năng tự động hóa và lập lịch này?

A. AWS DataSync  
B. AWS Snow Family  
C. AWS Transfer Family  
D. Amazon S3 Cross-Region Replication  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **AWS DataSync** hỗ trợ truyền tải dữ liệu giữa các dịch vụ lưu trữ nội bộ của AWS (**EFS sang S3**, S3 sang EFS, EFS sang EFS, FSx sang S3...).
- Tích hợp sẵn tính năng lập lịch tự động (**Task Scheduling**) chạy theo giờ, ngày hoặc tuần mà không cần viết script hay cấu hình cron thủ công.
- S3 Cross-Region Replication chỉ áp dụng giữa S3 với S3, không hỗ trợ nguồn là EFS.

**Tài liệu tham khảo:** AWS DataSync, Scheduled Data Transfer
</details>

---

### Câu hỏi 6
Một công ty muốn di chuyển một ứng dụng cũ lên AWS với ít sự can thiệp nhất. Ứng dụng này yêu cầu một phiên bản hệ điều hành đặc thù và các driver tùy biến sâu không thể tương thích với các dịch vụ đám mây quản lý (Managed Services). Chiến lược di chuyển nào là PHÙ HỢP NHẤT?

A. Tái cấu trúc (Refactor) sang kiến trúc serverless  
B. Đổi nền tảng (Replatform) sang dịch vụ được quản lý  
C. Nâng và Chuyển nguyên trạng (Rehost / Lift and Shift) lên máy ảo EC2  
D. Mua phần mềm SaaS thay thế (Repurchase)  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Chiến lược **Rehost (Lift and Shift)** chuyển nguyên vẹn máy chủ vật lý hoặc máy ảo on-premises lên máy ảo **Amazon EC2**.
- Amazon EC2 cho phép kiểm soát toàn diện cấp hệ điều hành (Guest OS) và hỗ trợ cài đặt các driver đặc thù riêng biệt mà ứng dụng cũ yêu cầu.

**Tài liệu tham khảo:** Migration Strategies, Rehost Pattern
</details>

---

### Câu hỏi 7
Một tập đoàn đang thực hiện di chuyển hơn 200 ứng dụng phân tán xuyên suốt nhiều tài khoản AWS và các Region khác nhau. Dịch vụ nào cung cấp bảng điều khiển trung tâm để theo dõi tiến độ tổng thể của toàn bộ chiến dịch di chuyển này?

A. AWS CloudWatch  
B. AWS Migration Hub  
C. AWS Systems Manager  
D. AWS Config  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Migration Hub** cung cấp một vị trí trung tâm duy nhất để theo dõi tiến độ di chuyển ứng dụng đám mây xuyên suốt nhiều tài khoản và region.
- Tổng hợp trạng thái từ nhiều công cụ khác nhau như: AWS Application Migration Service (MGN), AWS Database Migration Service (DMS), và các công cụ di chuyển của đối tác bên thứ ba.

**Tài liệu tham khảo:** AWS Migration Hub, Migration Tracking
</details>

---

### Câu hỏi 8
Một công ty cần di chuyển dữ liệu lớn từ cụm Hadoop HDFS on-premises sang Amazon S3. Dữ liệu bắt buộc phải được mã hóa bảo mật trên đường truyền (Encryption in Transit). Dịch vụ nào nên được sử dụng?

A. AWS Snowball  
B. AWS DataSync  
C. AWS Direct Connect  
D. AWS Storage Gateway  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS DataSync** hỗ trợ tích hợp sẵn giao thức kết nối trực tiếp với cụm **Hadoop Distributed File System (HDFS)** làm nguồn dữ liệu.
- Mọi dữ liệu truyền tải đều được tự động mã hóa trên đường truyền bằng giao thức **TLS/SSL** tiêu chuẩn cao và chuyển thẳng vào Amazon S3.

**Tài liệu tham khảo:** AWS DataSync, HDFS Migration
</details>

---

### Câu hỏi 9
Khi lập kế hoạch di chuyển cơ sở dữ liệu có lượng giao dịch lớn bằng AWS DMS, việc lựa chọn cấu hình máy chủ Replication Instance của DMS cần dựa trên tiêu chí nào để đảm bảo hiệu năng và tránh gây nghẽn cho database nguồn?

A. Luôn chọn instance nhỏ nhất để tiết kiệm chi phí  
B. Chọn loại instance dựa trên khối lượng tải giao dịch và dung lượng dữ liệu của database nguồn  
C. Luôn bắt buộc phải chọn loại instance lớn nhất có thể  
D. Kích thước instance không ảnh hưởng tới hiệu năng của DMS  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Máy chủ **DMS Replication Instance** chịu trách nhiệm đọc nhật ký giao dịch, lưu trữ bộ đệm trong RAM/Disk và chuyển đổi định dạng dữ liệu trước khi đẩy sang đích.
- Cấu hình instance (vCPU và RAM) phải được tính toán tương xứng với khối lượng giao dịch ghi (Throughput), dung lượng LOBs và độ phức tạp của các câu lệnh chuyển đổi dữ liệu.
- Nếu chọn instance quá nhỏ sẽ gây tích tụ bộ đệm, tăng độ trễ sao chép (Replication Lag) và có thể gây nghẽn log trên database nguồn.

**Tài liệu tham khảo:** AWS DMS, Replication Instance Sizing
</details>

---

### Câu hỏi 10
Một công ty muốn di chuyển một cơ sở dữ liệu Microsoft SQL Server on-premises lên AWS nhằm giảm thiểu tối đa các tác vụ quản trị vận hành (hạ tầng, sao lưu, vá lỗi) nhưng vẫn đảm bảo tính tương thích ứng dụng. Đích đến nào là TỐT NHẤT?

A. Amazon RDS for SQL Server  
B. Tự cài Microsoft SQL Server trên Amazon EC2  
C. Amazon Aurora PostgreSQL  
D. Amazon DynamoDB  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- **Amazon RDS for SQL Server** là dịch vụ cơ sở dữ liệu được quản lý toàn diện (Managed Service), tự động hóa các tác vụ bảo trì, sao lưu tự động, triển khai Multi-AZ độ sẵn sàng cao, đồng thời giữ nguyên 100% tính tương thích với Microsoft SQL Server (chiến lược **Replatform**).
- Tự cài trên EC2 vẫn đòi hỏi phải tự quản trị hệ điều hành và database engine.
- Chuyển sang Aurora PostgreSQL hoặc DynamoDB đòi hỏi phải viết lại mã nguồn ứng dụng.

**Tài liệu tham khảo:** AWS RDS, Replatform Strategy
</details>

---

### Câu hỏi 11
Trong quá trình di chuyển cơ sở dữ liệu bằng AWS DMS, loại Task (Migration Task Type) nào nên được lựa chọn để vừa tải dữ liệu ban đầu vừa duy trì sao chép liên tục các thay đổi mới phát sinh?

A. Full Load only (Chỉ tải toàn bộ một lần)  
B. CDC only (Chỉ sao chép dữ liệu thay đổi)  
C. Full Load + CDC  
D. Tạo nhiều task Full Load liên tiếp  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Chế độ **Full Load + CDC** là mẫu thiết kế tiêu chuẩn để đạt mục tiêu Zero-downtime:
  1. DMS thực hiện tải toàn bộ các bảng dữ liệu hiện có từ nguồn sang đích (Full Load).
  2. Đồng thời, DMS bắt giữ toàn bộ các giao dịch mới phát sinh trong lúc đang tải dữ liệu và ghi vào bộ đệm.
  3. Sau khi tải xong dữ liệu gốc, DMS tự động áp dụng các giao dịch thay đổi (CDC) và duy trì trạng thái đồng bộ thời gian thực cho đến khi đội kỹ thuật chuyển hướng ứng dụng chính thức (Cutover).

**Tài liệu tham khảo:** AWS DMS, Migration Task Types
</details>

---

### Câu hỏi 12
Một công ty có 500 TB dữ liệu cần chuyển từ on-premises lên AWS. Mặc dù công ty có đường truyền Internet 1 Gbps, nhưng quy định nghiệp vụ nghiêm ngặt không cho phép sử dụng hết băng thông mạng này cho việc truyền dữ liệu. Giải pháp nào là HIỆU QUẢ VỀ CHI PHÍ VÀ THỜI GIAN NHẤT?

A. Dùng AWS DataSync với tính năng giới hạn băng thông (Bandwidth Throttling)  
B. Đặt nhiều thiết bị AWS Snowball Edge gửi qua đường bưu điện  
C. Nâng cấp đường truyền Internet lên 10 Gbps  
D. Đăng ký một đường truyền riêng AWS Direct Connect 10 Gbps  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Với 500 TB dữ liệu, nếu bị bóp băng thông (throttling), việc truyền tải qua mạng sẽ mất nhiều tháng và tiềm ẩn nhiều rủi ro đứt gãy.
- Sử dụng **nhiều thiết bị AWS Snowball Edge (mỗi thiết bị 80 TB)** để sao chép song song trong mạng nội bộ rồi gửi bưu điện về AWS là phương án tiết kiệm chi phí nhất, bảo mật nhất và hoàn tất nhanh chóng trong vòng 1-2 tuần.

**Tài liệu tham khảo:** AWS Snowball, Large Data Migration
</details>

---

### Câu hỏi 13
Một ứng dụng Windows lưu trữ dữ liệu trên một ổ đĩa chia sẻ SMB on-premises. Công ty muốn di chuyển toàn bộ dữ liệu này lên AWS và các ứng dụng máy trạm vẫn tiếp tục truy cập dữ liệu bằng giao thức SMB nguyên bản. Giải pháp nào nên được triển khai?

A. Dùng DataSync chuyển dữ liệu lên S3, sau đó dùng S3 File Gateway  
B. Dùng AWS DataSync chuyển dữ liệu trực tiếp vào Amazon FSx for Windows File Server  
C. Dùng Snowball chuyển dữ liệu vào Amazon EFS  
D. Dùng Storage Gateway Volume Gateway  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Amazon FSx for Windows File Server** cung cấp hệ thống tệp tin Windows nguyên bản hỗ trợ đầy đủ giao thức **SMB**, phân quyền NTFS ACLs và tích hợp Active Directory.
- **AWS DataSync** hỗ trợ đọc trực tiếp từ nguồn SMB on-premises và chuyển thẳng dữ liệu kèm theo các thuộc tính bảo mật vào Amazon FSx for Windows File Server.
- Amazon EFS sử dụng giao thức NFS cho Linux, không hỗ trợ giao thức SMB nguyên bản.

**Tài liệu tham khảo:** AWS DataSync, FSx for Windows File Server
</details>

---

### Câu hỏi 14
Một công ty đang dùng AWS DMS để di chuyển cơ sở dữ liệu. Họ cần đảm bảo dữ liệu được mã hóa bảo mật cả trên đường truyền (In Transit) và khi lưu trữ (At Rest). Cần thực hiện cấu hình như thế nào?

A. AWS DMS không hỗ trợ mã hóa  
B. Bật mã hóa SSL/TLS cho các kết nối endpoint và sử dụng cơ sở dữ liệu RDS có kích hoạt mã hóa KMS at-rest  
C. Bắt buộc phải dùng VPN cho toàn bộ kết nối  
D. Mã hóa là tự động và không thể tùy biến  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **Mã hóa trên đường truyền (In Transit)**: Cấu hình chứng chỉ SSL/TLS trên Source Endpoint và Target Endpoint của AWS DMS.
- **Mã hóa khi lưu trữ (At Rest)**: Cấu hình mã hóa bằng AWS KMS trên cả DMS Replication Instance (cho các tệp đệm và log) và trên target database (Amazon RDS/Aurora Storage Encryption).

**Tài liệu tham khảo:** AWS DMS Security, Encryption
</details>

---

### Câu hỏi 15
Một Solutions Architect cần lên lịch chạy một tác vụ AWS DataSync tự động vào lúc 2:00 AM UTC mỗi ngày. Cần cấu hình như thế nào?

A. DataSync không hỗ trợ lên lịch  
B. Sử dụng tính năng Task Scheduling được tích hợp sẵn trong cấu hình của AWS DataSync  
C. Dùng Amazon EventBridge để kích hoạt task DataSync  
D. Dùng hàm AWS Lambda với biểu thức cron  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- AWS DataSync đã tích hợp sẵn tính năng **Task Scheduling** ngay trong giao diện cấu hình của nó: Cho phép người dùng dễ dàng chọn tần suất chạy định kỳ hàng giờ, hàng ngày, hàng tuần hoặc nhập biểu thức cron mà không cần phụ thuộc vào dịch vụ bên ngoài.

**Tài liệu tham khảo:** AWS DataSync, Task Scheduling
</details>

---

### Câu hỏi 16
Trong quá trình đánh giá danh mục ứng dụng để di chuyển lên đám mây, một công ty phát hiện một số hệ thống cũ đã không còn người sử dụng và quyết định tắt bỏ hoàn toàn để tiết kiệm chi phí và giảm độ phức tạp quản trị. Quyết định này đại diện cho chiến lược nào trong mô hình 6R?

A. Rehost  
B. Replatform  
C. Retire  
D. Retain  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Chiến lược **Retire (Ngừng hoạt động / Đào thải)** trong khung chiến lược 6R của AWS là việc chủ động xác định và tắt bỏ các ứng dụng hoặc tài nguyên dư thừa, lỗi thời không còn mang lại giá trị kinh doanh, giúp tiết kiệm chi phí và tập trung nguồn lực cho các hệ thống cốt lõi.

**Tài liệu tham khảo:** 6 R's of Migration, Retire Strategy
</details>

---

### Câu hỏi 17
Trong quá trình di chuyển cơ sở dữ liệu bằng AWS DMS, máy chủ DMS Replication Instance được đặt trong cùng một VPC với database Amazon RDS đích nhưng không thể thiết lập kết nối tới RDS. Nguyên nhân phổ biến NHẤT là gì?

A. Replication instance có cấu hình quá nhỏ  
B. Security Group gắn với database RDS đích chưa mở luật Inbound cho phép traffic đi vào từ Replication Instance  
C. DMS không hỗ trợ Amazon RDS làm đích  
D. SSL phải bị tắt trên RDS  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Đây là lỗi cấu hình mạng phổ biến nhất: **Security Group của RDS instance** mặc định chặn toàn bộ inbound traffic. Cần phải thêm một Inbound Rule cho phép cổng kết nối của database (ví dụ port 3306 cho MySQL, 5432 cho PostgreSQL) có nguồn là Security Group của máy chủ DMS Replication Instance hoặc dải IP của nó.

**Tài liệu tham khảo:** AWS DMS, VPC Security Groups
</details>

---

### Câu hỏi 18
Một doanh nghiệp chuẩn bị triển khai một chiến dịch di chuyển quy mô lớn lên AWS và cần một bộ giải pháp toàn diện để: tự động khảo sát hạ tầng on-premises hiện tại, phân tích mức độ phụ thuộc giữa các ứng dụng và theo dõi tiến độ tổng thể. Cặp dịch vụ nào đáp ứng hoàn hảo yêu cầu này?

A. Chỉ dùng AWS Migration Hub  
B. Chỉ dùng AWS Application Discovery Service  
C. Kết hợp cả AWS Migration Hub và AWS Application Discovery Service  
D. AWS CloudEndure  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- **AWS Application Discovery Service**: Đóng vai trò khảo sát, quét và thu thập dữ liệu về cấu hình máy chủ, mức độ sử dụng tài nguyên và bản đồ các kết nối mạng phụ thuộc (Dependencies) giữa các ứng dụng on-premises.
- **AWS Migration Hub**: Tiếp nhận dữ liệu khám phá từ Application Discovery Service để lập kế hoạch di chuyển và cung cấp bảng điều khiển trung tâm theo dõi tiến độ di chuyển của toàn bộ dự án.

**Tài liệu tham khảo:** Migration Hub, Application Discovery Service
</details>

---

### Câu hỏi 19
Một công ty muốn sử dụng AWS DataSync để truyền tải dữ liệu nhưng yêu cầu phải đảm bảo chắc chắn rằng các tệp tin sau khi truyền lên đám mây hoàn toàn giống hệt 100% với tệp tin gốc tại nguồn. Tính năng nào của DataSync đảm bảo điều này?

A. DataSync không có cơ chế kiểm tra dữ liệu  
B. Tính năng kiểm tra tính toàn vẹn dữ liệu tích hợp sẵn (Built-in Data Integrity Verification)  
C. Người dùng phải tự chạy lệnh đối chiếu mã băm MD5 thủ công  
D. Dùng CloudWatch để theo dõi  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- **AWS DataSync** tích hợp sẵn cơ chế **kiểm tra tính toàn vẹn của dữ liệu (Data Integrity Verification)**: DataSync tự động tính toán mã băm (Checksums) của dữ liệu tại nguồn và đối chiếu với dữ liệu ghi tại đích (cả trong quá trình truyền tải và khi hoàn tất tác vụ), đảm bảo dữ liệu không bị suy hao hay sai lệch.

**Tài liệu tham khảo:** AWS DataSync, Data Integrity
</details>

---

### Câu hỏi 20
Một tổ chức đang di chuyển ứng dụng lên AWS và quyết định tái cấu trúc lại một ứng dụng nguyên khối (Monolithic) đồ sộ thành một hệ sinh thái các vi dịch vụ (Microservices) chạy trên container và serverless. Chiến lược di chuyển nào đang được áp dụng?

A. Rehost  
B. Replatform  
C. Refactor / Re-architect  
D. Repurchase  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Chiến lược **Refactor / Re-architect (Tái cấu trúc kiến trúc)** là việc thiết kế và viết lại kiến trúc ứng dụng để tận dụng tối đa các đặc tính ưu việt của điện toán đám mây Cloud-Native (chuyển Monolith thành Microservices chạy trên Amazon ECS/EKS hoặc Serverless với AWS Lambda).
- Đây là chiến lược tốn kém thời gian và chi phí nhất nhưng mang lại hiệu quả vận hành, khả năng mở rộng và tối ưu hóa tài nguyên cao nhất.

**Tài liệu tham khảo:** 6 R's of Migration, Refactor Strategy
</details>

---

## Tổng kết Chương Di Chuyển và Truyền Tải Dữ Liệu (Migration)

**Tổng số câu hỏi**: 20  
**Các chủ đề đã bao phủ**:
- Khung chiến lược 6R (Rehost, Replatform, Repurchase, Refactor, Retire, Retain)
- AWS DMS (Homogeneous vs Heterogeneous, CDC continuous replication, Full Load + CDC)
- AWS Schema Conversion Tool (SCT chuyển đổi schema và stored procedures)
- AWS DataSync (Truyền tải tệp tin tốc độ cao, HDFS/NFS/SMB, Lập lịch tự động, Data Integrity)
- AWS Snow Family (Snowcone, Snowball Edge 80 TB, Snowmobile 100 PB)
- AWS Transfer Family (Quản lý kết nối SFTP/FTPS/FTP vào S3)
- AWS Application Migration Service (MGN - Rehost máy chủ)
- AWS Application Discovery Service & AWS Migration Hub (Khảo sát và theo dõi tập trung)
- Amazon FSx for Windows File Server (Hỗ trợ SMB nguyên bản cho ứng dụng Windows)
