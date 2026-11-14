# AWS Fundamentals - Bộ Câu Hỏi Ôn Luyện (Practice Questions)

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi tự biên soạn** phục vụ mục đích học tập và ôn thi dựa trên tài liệu chính thức của AWS. Đây **KHÔNG PHẢI là đề thi lộ (exam dumps)** từ kỳ thi chứng chỉ chính thức của AWS.

## Bộ câu hỏi chuẩn format thi SAA-C03

---

### Câu hỏi 1
Một công ty đang triển khai một ứng dụng mới lên AWS và cần đảm bảo mức độ sẵn sàng cao nhất cùng khả năng chịu lỗi (fault tolerance). Ứng dụng bắt buộc phải tiếp tục hoạt động bình thường ngay cả khi toàn bộ một trung tâm dữ liệu gặp sự cố. Thành phần hạ tầng nào của AWS nên được sử dụng?

A. Triển khai trên nhiều Edge Locations  
B. Triển khai trên nhiều Availability Zones (Multi-AZ) trong cùng một Region  
C. Triển khai trên nhiều Regions  
D. Triển khai sử dụng AWS Local Zones  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Các Availability Zone (AZ) là các trung tâm dữ liệu độc lập về mặt vật lý nằm trong cùng một Region.
- Triển khai trên nhiều AZ (Multi-AZ) giúp bảo vệ ứng dụng trước sự cố sập một trung tâm dữ liệu hoàn chỉnh.
- Đây là giải pháp tiêu chuẩn kiến trúc cho bài toán tính sẵn sàng cao (High Availability) trong một Region.
- Phương án C (nhiều Regions) dùng cho chiến lược khắc phục thảm họa (Disaster Recovery), không chỉ đơn thuần là sự cố data center.
- Edge Locations dùng để phân phối nội dung tĩnh/động (CDN), không dùng để lưu trữ và chạy ứng dụng.
- Local Zones dùng để đạt độ trễ cực thấp tại đô thị nhưng không mang lại tính chịu lỗi tương tự Multi-AZ.

**Tài liệu tham khảo:** AWS Global Infrastructure, Well-Architected Framework - Reliability Pillar
</details>

---

### Câu hỏi 2
Một giải pháp kiến trúc sư cần thiết kế hệ thống nhằm giảm thiểu tối đa độ trễ (latency) cho người dùng toàn cầu khi truy cập các nội dung tĩnh. Sự kết hợp dịch vụ AWS nào sau đây nên được sử dụng?

A. Amazon S3 kết hợp Cross-Region Replication  
B. Amazon CloudFront với S3 làm máy chủ nguồn (origin)  
C. Amazon S3 kết hợp Transfer Acceleration  
D. Nhiều EC2 instances đặt tại các Region khác nhau  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- CloudFront là mạng phân phối nội dung (CDN) của AWS với hơn 400 Edge Locations trên toàn cầu.
- CloudFront lưu bản sao bộ nhớ đệm (cache) gần vị trí địa lý của người dùng nhất, từ đó giảm tối đa độ trễ tải trang.
- S3 đóng vai trò là kho lưu trữ gốc (origin) cho nội dung tĩnh (ảnh, video, HTML, JS).
- Phương án A tăng tính dự phòng dữ liệu nhưng không tối ưu hóa độ trễ tải nội dung cho người dùng cuối.
- Phương án C (Transfer Acceleration) tối ưu tốc độ tải tệp LÊN (upload) S3, không phục vụ phân phối tải về cho người dùng web.
- Phương án D tốn kém chi phí và phức tạp trong việc quản lý và vận hành.

**Tài liệu tham khảo:** CloudFront, Edge Locations, Global Infrastructure
</details>

---

### Câu hỏi 3
Theo Mô hình đồng chịu trách nhiệm bảo mật của AWS (Shared Responsibility Model), mục nào sau đây thuộc trách nhiệm của AWS?

A. Mã hóa dữ liệu lưu trữ (at-rest) trong Amazon S3  
B. Cập nhật bản vá hệ điều hành khách (guest OS) trên EC2  
C. An ninh vật lý của các trung tâm dữ liệu  
D. Cấu hình các nhóm bảo mật (Security Groups)  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- AWS chịu trách nhiệm về "Bảo mật CHO đám mây" (Security OF the Cloud) – bao gồm toàn bộ hạ tầng vật lý.
- Điều này bao gồm bảo vệ an ninh vật lý của data center, phần cứng máy chủ, hệ thống làm mát và cáp mạng.
- Khách hàng chịu trách nhiệm về "Bảo mật TRONG đám mây" (Security IN the Cloud).
- Các phương án A, B, và D đều là trách nhiệm cấu hình của khách hàng.

**Tài liệu tham khảo:** AWS Shared Responsibility Model
</details>

---

### Câu hỏi 4
Một công ty khởi nghiệp muốn triển khai ứng dụng mà không cần phải bận tâm quản trị máy chủ, hệ điều hành hay môi trường runtime. Danh mục dịch vụ AWS nào phù hợp nhất với yêu cầu này?

A. Hạ tầng dưới dạng dịch vụ (Infrastructure as a Service - IaaS)  
B. Nền tảng dưới dạng dịch vụ (Platform as a Service - PaaS)  
C. Phần mềm dưới dạng dịch vụ (Software as a Service - SaaS)  
D. Hàm dưới dạng dịch vụ (Function as a Service - FaaS)  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Dịch vụ PaaS (như AWS Elastic Beanstalk) trừu tượng hóa toàn bộ việc quản lý hạ tầng phần cứng và OS.
- Người dùng chỉ cần upload mã nguồn ứng dụng mà không phải cấu hình máy tính ảo hay cập nhật hệ điều hành.
- IaaS (như Amazon EC2) yêu cầu người dùng tự quản lý và cài đặt hệ điều hành máy ảo.
- SaaS là các ứng dụng hoàn chỉnh sẵn dùng (như Amazon Chime, Microsoft 365).
- PaaS là lựa chọn chuẩn nhất khi muốn triển khai nguyên vẹn một ứng dụng web mà không cần quản trị máy chủ.

**Tài liệu tham khảo:** AWS Service Categories, Cloud Computing Models
</details>

---

### Câu hỏi 5
Một doanh nghiệp có yêu cầu tuân thủ pháp lý nghiêm ngặt rằng dữ liệu lưu trữ trên AWS tuyệt đối không được phép rời khỏi một phạm vi địa lý nhất định. Điều này có thể đạt được bằng cách nào?

A. Bật dịch vụ AWS GuardDuty  
B. Chọn đúng AWS Region phù hợp và không bật các tính năng sao chép đa vùng (cross-region)  
C. Sử dụng AWS Organizations kết hợp Service Control Policies  
D. Bật AWS CloudTrail  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Dữ liệu lưu trong một AWS Region sẽ ở nguyên tại Region đó trừ khi người dùng chủ động cấu hình sao chép hoặc truyền tải ra ngoài.
- Bằng cách chọn Region đặt tại quốc gia/vùng cần tuân thủ và không bật tính năng Cross-Region Replication, dữ liệu sẽ đảm bảo tuân thủ quyền cư trú dữ liệu (Data Residency).
- GuardDuty là dịch vụ phát hiện mối đe dọa bảo mật, không quản lý nơi lưu trữ dữ liệu.
- CloudTrail dùng để ghi nhật ký hoạt động API, không kiểm soát vị trí lưu trữ.

**Tài liệu tham khảo:** AWS Regions, Data Sovereignty, Compliance
</details>

---

### Câu hỏi 6
Trụ cột nào trong Khung kiến trúc tối ưu (AWS Well-Architected Framework) tập trung vào khả năng tự phục hồi sau lỗi và tự động mở rộng tài nguyên tính toán linh hoạt theo nhu cầu?

A. Operational Excellence (Vận hành xuất sắc)  
B. Security (Bảo mật)  
C. Reliability (Độ tin cậy)  
D. Performance Efficiency (Hiệu quả hiệu năng)  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- Trụ cột **Reliability (Độ tin cậy)** tập trung vào khả năng của hệ thống trong việc phục hồi sau sự cố gián đoạn hạ tầng và tự động co giãn tài nguyên để đảm bảo dịch vụ luôn sẵn sàng.
- Các khía cạnh then chốt: Chịu lỗi (fault tolerance), tự phục hồi (self-healing), sao lưu và khôi phục sau thảm họa (disaster recovery).

**Tài liệu tham khảo:** AWS Well-Architected Framework - Reliability Pillar
</details>

---

### Câu hỏi 7
Một công ty muốn ước tính trước tổng chi phí vận hành kiến trúc hệ thống dự kiến trên AWS trước khi triển khai thực tế. Công cụ nào của AWS nên được sử dụng?

A. AWS Cost Explorer  
B. AWS Budgets  
C. AWS Pricing Calculator  
D. AWS Cost and Usage Report  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **AWS Pricing Calculator** là công cụ trực tuyến giúp dự toán và ước tính chi phí cho các kiến trúc dự kiến xây dựng trên AWS.
- Cost Explorer dùng để phân tích chi phí LỊCH SỬ đã phát sinh.
- AWS Budgets dùng để thiết lập ngân sách và gửi cảnh báo khi chi phí chạm ngưỡng.
- Cost and Usage Report cung cấp bảng kê chi tiết chi phí đã sử dụng.

**Tài liệu tham khảo:** AWS Pricing Tools, Cost Management
</details>

---

### Câu hỏi 8
Một ứng dụng yêu cầu độ trễ từ 15 mili-giây trở xuống đối với người dùng tập trung tại một khu vực đô thị cụ thể. Thành phần hạ tầng nào của AWS nên được sử dụng?

A. AWS Region  
B. Availability Zone  
C. AWS Local Zone  
D. AWS Wavelength Zone  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **AWS Local Zones** đặt các dịch vụ tính toán, lưu trữ và cơ sở dữ liệu ngay gần các trung tâm công nghiệp/đô thị lớn.
- Được thiết kế đặc biệt cho các ứng dụng đòi hỏi độ trễ dưới 10 mili-giây (single-digit millisecond latency).
- Wavelength Zone dành riêng cho ứng dụng tích hợp mạng di động viễn thông 5G.

**Tài liệu tham khảo:** AWS Local Zones, Global Infrastructure
</details>

---

### Câu hỏi 9
Dịch vụ AWS nào cung cấp giao diện quản trị tập trung nhiều tài khoản AWS trong cùng một tổ chức doanh nghiệp?

A. AWS IAM  
B. AWS Organizations  
C. AWS Control Tower  
D. AWS Systems Manager  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Organizations** là dịch vụ nền tảng giúp quản lý tập trung nhiều tài khoản AWS.
- Cung cấp tính năng gộp hóa đơn (Consolidated Billing), tự động tạo tài khoản và quản lý chính sách toàn diện (SCPs).
- Control Tower là công cụ thiết lập môi trường dựa trên AWS Organizations.
- IAM chỉ quản trị người dùng và nhóm quyền bên trong MỘT tài khoản đơn lẻ.

**Tài liệu tham khảo:** AWS Organizations, Account Management
</details>

---

### Câu hỏi 10
Theo AWS Well-Architected Framework, nguyên tắc thiết kế nào sau đây được khuyến nghị cho trụ cột Bảo mật (Security)?

A. Xây dựng nền tảng định danh vững chắc (Implement a strong identity foundation)  
B. Triển khai quy mô toàn cầu chỉ trong vài phút (Go global in minutes)  
C. Ngừng tiêu tốn tiền bạc cho việc vận hành data center (Stop spending money on data center operations)  
D. Triển khai các vòng lặp phản hồi (Implement feedback loops)  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A**

**Giải thích:**
- "Implement a strong identity foundation" là nguyên tắc thiết kế trọng tâm của trụ cột Security.
- Bao gồm: Áp dụng nguyên tắc quyền tối thiểu (least privilege), phân tách trách nhiệm, xác thực đa yếu tố (MFA) và quản lý định danh tập trung.
- Phương án B và C là lợi ích chung của điện toán đám mây.
- Phương án D thuộc trụ cột Operational Excellence.

**Tài liệu tham khảo:** AWS Well-Architected Framework - Security Pillar Design Principles
</details>

---

### Câu hỏi 11
Một công ty muốn dùng AWS CLI để tự động hóa hạ tầng nhưng muốn tránh việc nhúng thông tin đăng nhập dài hạn (access keys) vào các đoạn mã script. Đâu là giải pháp tối ưu nhất (BEST practice)?

A. Sử dụng thông tin đăng nhập của Root Account  
B. Tạo một IAM User và lưu Access Key trực tiếp trong file script  
C. Sử dụng IAM Role với thông tin xác thực bảo mật tạm thời (temporary security credentials)  
D. Sử dụng Access Key không kèm Secret Key  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- IAM Roles cung cấp thông tin xác thực tạm thời thông qua AWS Security Token Service (STS).
- Các khóa tạm thời này tự động xoay vòng (rotate) và hết hạn sau một khoảng thời gian ngắn, loại bỏ rủi ro lộ khóa dài hạn.
- Tuyệt đối không bao giờ dùng Root Account cho các tác vụ hàng ngày và không hardcode khóa trong file script.

**Tài liệu tham khảo:** IAM Best Practices, AWS CLI Security
</details>

---

### Câu hỏi 12
Những lợi ích nào sau đây đạt được khi sử dụng AWS Regions? (Chọn HAI đáp án)

A. Giảm độ trễ cho người dùng tại các khu vực địa lý cụ thể  
B. Tự động sao chép dữ liệu giữa tất cả các Region  
C. Tuân thủ các quy định về quyền cư trú dữ liệu (Data Sovereignty)  
D. Chi phí rẻ hơn so với việc chỉ sử dụng một Region duy nhất  
E. Tự động chuyển đổi dự phòng (failover) giữa các Region khi có sự cố  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: A, C**

**Giải thích:**
- **A đúng**: Đặt tài nguyên ở Region gần người dùng giúp giảm khoảng cách truyền dữ liệu, hạ thấp độ trễ.
- **C đúng**: Các Region giúp doanh nghiệp đáp ứng đúng yêu cầu pháp lý về vị trí đặt dữ liệu trong nước.
- B sai: Sao chép dữ liệu giữa các Region KHÔNG tự động diễn ra, bạn phải tự cấu hình.
- D sai: Dùng nhiều Region thường phát sinh thêm chi phí đường truyền liên vùng và chi phí tài nguyên nhân bản.
- E sai: Tự động failover giữa các Region không có sẵn mặc định mà phải do kiến trúc sư thiết kế (ví dụ dùng Route 53 DNS Failover).

**Tài liệu tham khảo:** AWS Regions, Global Infrastructure Benefits
</details>

---

### Câu hỏi 13
Một kiến trúc sư giải pháp cần thiết kế hệ thống tuân theo nguyên tắc "Thiết kế có tính toán đến sự cố" (Design for Failure) của Well-Architected Framework. Hướng tiếp cận nào nên được áp dụng?

A. Chỉ sử dụng loại máy ảo EC2 lớn nhất để ngăn chặn tình trạng quá tải  
B. Thiết kế ứng dụng có khả năng xử lý sự cố của từng thành phần một cách êm thuận (gracefully)  
C. Triển khai toàn bộ tài nguyên vào một Availability Zone duy nhất cho đơn giản  
D. Phụ thuộc hoàn toàn vào bộ phận hỗ trợ AWS Support khi có sự cố  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Nguyên tắc "Design for Failure" đặt giả định rằng bất kỳ phần cứng hay dịch vụ nào cũng có thể gặp sự cố bất cứ lúc nào, vì vậy ứng dụng phải được thiết kế để tự động phục hồi hoặc giảm tải tính năng một cách êm thuận (graceful degradation) mà không làm sập toàn bộ hệ thống.
- Sử dụng máy ảo lớn không ngăn được sự cố phần cứng của máy chủ vật lý.
- Triển khai vào một AZ duy nhất tạo ra điểm nghẽn sụp đổ đơn lẻ (Single Point of Failure).

**Tài liệu tham khảo:** AWS Well-Architected Framework - Reliability Pillar
</details>

---

### Câu hỏi 14
Phát biểu nào sau đây về AWS Edge Locations là CHÍNH XÁC?

A. Edge Locations chỉ dùng duy nhất cho dịch vụ phân phối nội dung CloudFront  
B. Số lượng Edge Locations ít hơn số lượng AWS Regions  
C. Edge Locations có thể được sử dụng cho cả phân phối nội dung và tính toán tại biên (Edge Computing)  
D. Edge Locations có chức năng tương tự như các Availability Zones  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- Edge Locations phục vụ phân phối nội dung tĩnh/động (CloudFront), quản lý DNS (Route 53), bảo mật (WAF/Shield) VÀ hỗ trợ tính toán tại biên (Edge Computing) thông qua **Lambda@Edge** và **CloudFront Functions**.
- Hiện có hơn 400 Edge Locations, nhiều hơn rất nhiều so với hơn 30 Regions.

**Tài liệu tham khảo:** AWS Global Infrastructure - Edge Locations
</details>

---

### Câu hỏi 15
Một doanh nghiệp muốn nhận cảnh báo tự động qua email khi chi phí sử dụng AWS hàng tháng của họ vượt quá một hạn mức định trước. Dịch vụ nào nên được sử dụng?

A. AWS Cost Explorer  
B. AWS Budgets  
C. AWS Pricing Calculator  
D. AWS Trusted Advisor  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Budgets** cho phép bạn đặt các hạn mức ngân sách tùy chỉnh (theo chi phí thực tế hoặc dự báo) và tự động kích hoạt thông báo cảnh báo qua Amazon SNS hoặc Email khi chi phí vượt ngưỡng quy định.
- Cost Explorer dùng để trực quan hóa và phân tích xu hướng chi phí, không có tính năng đặt ngưỡng cảnh báo thời gian thực như Budgets.

**Tài liệu tham khảo:** AWS Budgets, Cost Management
</details>

---

### Câu hỏi 16
Theo Mô hình đồng chịu trách nhiệm bảo mật của AWS, bên nào chịu trách nhiệm vá lỗi bảo mật cho lớp ảo hóa Hypervisor nền tảng của các máy ảo EC2?

A. Khách hàng (Customer)  
B. AWS  
C. Cả AWS và Khách hàng  
D. Nhà cung cấp bên thứ ba  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Hypervisor là lớp phần mềm ảo hóa thuộc cơ sở hạ tầng nền tảng của AWS (Bảo mật CHO đám mây). Do đó AWS hoàn toàn chịu trách nhiệm vá lỗi và bảo mật cho lớp này.
- Khách hàng chịu trách nhiệm cập nhật hệ điều hành khách (Guest OS) mà họ cài trên EC2 (như Windows Server, Ubuntu, Amazon Linux).

**Tài liệu tham khảo:** AWS Shared Responsibility Model - EC2
</details>

---

### Câu hỏi 17
Một công ty viễn thông muốn triển khai các ứng dụng siêu độ trễ đặt ngay tại biên mạng di động 5G phục vụ người dùng smartphone. Dịch vụ AWS nào phù hợp nhất?

A. AWS Local Zones  
B. AWS Wavelength  
C. AWS Outposts  
D. AWS Direct Connect  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Wavelength** nhúng hạ tầng tính toán và lưu trữ AWS trực tiếp bên trong các trung tâm dữ liệu của nhà mạng viễn thông 5G, giúp lưu lượng truy cập từ thiết bị 5G kết nối tới máy chủ mà không cần đi vòng qua Internet công cộng, đạt độ trễ cực thấp.
- Local Zones đặt ở các khu vực đô thị nói chung, không tích hợp trực tiếp vào hạ tầng trạm phát sóng 5G.
- Outposts là giải pháp lắp tủ rack phần cứng AWS vào chính data center riêng của khách hàng.

**Tài liệu tham khảo:** AWS Wavelength, Edge Computing
</details>

---

### Câu hỏi 18
Trụ cột nào của AWS Well-Architected Framework chứa nguyên tắc thiết kế "Ngừng đoán nhu cầu năng lực phần cứng" (Stop guessing your capacity needs)?

A. Cost Optimization (Tối ưu chi phí)  
B. Performance Efficiency (Hiệu quả hiệu năng)  
C. Reliability (Độ tin cậy)  
D. Operational Excellence (Vận hành xuất sắc)  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Nguyên tắc "Stop guessing your capacity needs" thuộc trụ cột **Performance Efficiency**.
- Thay vì phải mua dư thừa máy chủ vật lý đề phòng lượng truy cập cao điểm, trên AWS ta sử dụng các dịch vụ có tính đàn hồi (Auto Scaling, Serverless) để hệ thống tự động tăng/giảm theo tải thực tế.

**Tài liệu tham khảo:** AWS Well-Architected Framework - Performance Efficiency Pillar
</details>

---

### Câu hỏi 19
Một doanh nghiệp có nhiều nhóm phát triển phần mềm độc lập cần các tài khoản AWS riêng biệt để cách ly môi trường, nhưng ban giám đốc muốn nhận một hóa đơn thanh toán tổng hợp duy nhất. Họ nên triển khai giải pháp nào?

A. AWS Control Tower  
B. AWS Organizations kết hợp tính năng Consolidated Billing  
C. Tạo nhiều IAM Users trong cùng một tài khoản  
D. AWS Resource Groups  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Organizations** với tính năng **Consolidated Billing (Gộp hóa đơn)** là câu trả lời trực tiếp và cốt lõi nhất. Mỗi nhóm có một tài khoản AWS độc lập để cách ly tài nguyên hoàn toàn, trong khi hóa đơn được gom về tài khoản quản trị (Management Account).
- IAM Users không tạo ra sự cách ly ở cấp độ tài khoản (vẫn dùng chung giới hạn tài nguyên và network của một tài khoản).

**Tài liệu tham khảo:** AWS Organizations, Consolidated Billing
</details>

---

### Câu hỏi 20
Mục đích cốt lõi hàng đầu của các Availability Zone (AZ) trong một AWS Region là gì?

A. Cung cấp các mức giá dịch vụ khác nhau  
B. Mang lại khả năng chịu lỗi (fault tolerance) và tính sẵn sàng cao (high availability)  
C. Cung cấp các bộ tính năng dịch vụ AWS khác nhau  
D. Giảm thiểu chi phí truyền dữ liệu  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Mục tiêu chính của Availability Zones là cung cấp khả năng cô lập lỗi. Mỗi AZ có hệ thống điện, làm mát và kết nối mạng riêng biệt, đảm bảo sự cố tại một data center không làm ảnh hưởng đến các AZ còn lại trong cùng một Region.

**Tài liệu tham khảo:** AWS Availability Zones, High Availability Architecture
</details>

---

### Câu hỏi 21
Một tập đoàn sở hữu 50 tài khoản AWS và muốn quản lý hóa đơn thanh toán tập trung đồng thời áp dụng các chính sách bảo mật bắt buộc trên toàn bộ các tài khoản. Dịch vụ AWS nào nên được sử dụng?

A. AWS IAM  
B. AWS Organizations  
C. AWS Control Tower  
D. AWS Systems Manager  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Organizations** cho phép tập hợp nhiều tài khoản vào các Đơn vị Tổ chức (Organizational Units - OUs), gộp hóa đơn thanh toán và áp dụng các chính sách **Service Control Policies (SCPs)** để thiết lập rào chắn bảo mật bắt buộc trên quy mô toàn tập đoàn.

**Tài liệu tham khảo:** AWS Organizations, Multi-Account Strategy
</details>

---

### Câu hỏi 22
Đội ngũ an ninh mạng muốn ngăn chặn tất cả các tài khoản thành viên trong AWS Organization tạo tài nguyên ở bất kỳ Region nào ngoại trừ `us-east-1` và `eu-west-1`. Yêu cầu này nên được triển khai như thế nào?

A. Tạo các IAM Policy trong từng tài khoản để giới hạn Region  
B. Sử dụng các quy tắc AWS Config để phát hiện tài nguyên vi phạm  
C. Tạo một Service Control Policy (SCP) với điều kiện Deny các hành động ở các Region khác  
D. Sử dụng AWS Firewall Manager để chặn truy cập Region  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **Service Control Policies (SCPs)** là cơ chế kiểm soát mang tính ngăn chặn từ gốc (preventive control) ở cấp độ tổ chức.
- Người quản trị tài khoản thành viên (dù có quyền Administrator trong tài khoản con) cũng KHÔNG THỂ ghi đè hoặc vượt qua rào cản do SCP đặt ra.
- IAM Policy trong tài khoản con có thể bị Admin tài khoản con sửa lại.
- AWS Config chỉ mang tính phát hiện (detective) sau khi tài nguyên đã được tạo ra, không ngăn chặn được hành động tạo.

**Tài liệu tham khảo:** Service Control Policies, AWS Organizations
</details>

---

### Câu hỏi 23
Phát biểu nào sau đây về Service Control Policies (SCPs) là ĐÚNG?

A. SCPs cấp thêm quyền hạn truy cập cho người dùng và IAM roles  
B. SCPs tác động và chi phối cả tài khoản quản trị (Management Account)  
C. SCPs định nghĩa ranh giới trần quyền hạn tối đa cho các tài khoản thành viên  
D. SCPs chỉ có thể gán cho từng tài khoản riêng lẻ, không thể gán cho OU  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- SCPs hoạt động như những **rào chắn (guardrails)**: Chúng chỉ giới hạn trần quyền hạn tối đa, KHÔNG cấp thêm bất kỳ quyền hạn nào.
- SCPs KHÔNG BAO GIỜ ảnh hưởng lên Management Account.
- SCPs có thể gán lên Root, OU hoặc từng tài khoản đơn lẻ và được thừa kế từ trên xuống dưới.

**Tài liệu tham khảo:** Service Control Policies, Permission Boundaries
</details>

---

### Câu hỏi 24
Một doanh nghiệp muốn thiết lập nhanh một môi trường đa tài khoản an toàn tuân thủ theo các Best Practices của AWS, có tính năng tự động tạo tài khoản mới và áp dụng sẵn các rào chắn quản trị (guardrails). Dịch vụ nào nên được chọn?

A. AWS Organizations  
B. AWS Control Tower  
C. AWS CloudFormation StackSets  
D. AWS Service Catalog  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- **AWS Control Tower** là giải pháp tốt nhất khi đề bài yêu cầu: Thiết lập nhanh (vài click), tự động hóa, theo chuẩn Best Practices, có sẵn Landing Zone, Account Factory và Guardrails cấu hình sẵn.
- Control Tower hoạt động trên nền tảng AWS Organizations nhưng tự động hóa toàn bộ các bước cấu hình phức tạp.

**Tài liệu tham khảo:** AWS Control Tower, Landing Zone
</details>

---

### Câu hỏi 25
Một công ty có một tài khoản mạng tập trung (Centralized Networking Account) và muốn chia sẻ các VPC Subnet cho nhiều tài khoản ứng dụng khác sử dụng chung mà không cần tạo lặp lại nhiều VPC. Dịch vụ AWS nào cho phép làm điều này?

A. VPC Peering  
B. AWS Transit Gateway  
C. AWS Resource Access Manager (RAM)  
D. AWS PrivateLink  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: C**

**Giải thích:**
- **AWS Resource Access Manager (RAM)** cho phép chia sẻ tài nguyên AWS (đặc biệt là VPC Subnets, Transit Gateway, Route 53 Rules...) an toàn giữa nhiều tài khoản trong cùng Organization.
- Tài nguyên VPC vẫn nằm dưới quyền sở hữu của tài khoản mạng, nhưng các tài khoản ứng dụng có thể khởi chạy máy ảo EC2 trực tiếp vào các Subnet được chia sẻ đó.
- VPC Peering hay Transit Gateway chỉ dùng để kết nối mạng giữa các VPC khác nhau, không có tính năng chia sẻ Subnet.

**Tài liệu tham khảo:** AWS Resource Access Manager, VPC Subnet Sharing
</details>

---

### Câu hỏi 26
Một công ty sử dụng AWS Organizations với tính năng Consolidated Billing. Họ nhận thấy mình được áp dụng mức giá chiết khấu theo dung lượng (volume discount) cho dung lượng lưu trữ trên Amazon S3, mặc dù không có tài khoản đơn lẻ nào đạt đủ dung lượng yêu cầu. Lý do là gì?

A. AWS tự động giảm giá cho tất cả khách hàng dùng Organizations  
B. Consolidated Billing cộng gộp mức sử dụng của tất cả các tài khoản trong tổ chức để tính bậc chiết khấu  
C. Tài khoản Management Account nhận tất cả mức giảm giá  
D. Các chính sách SCP tự động kích hoạt tính năng tiết kiệm chi phí  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Với **Consolidated Billing**, AWS coi toàn bộ các tài khoản trong cùng Organization là một thực thể thanh toán duy nhất. Tổng dung lượng sử dụng S3 của tất cả các tài khoản thành viên được cộng dồn lại để xét mức chiết khấu theo khối lượng (Volume Pricing Tier), giúp tiết kiệm chi phí tối đa.

**Tài liệu tham khảo:** AWS Organizations, Consolidated Billing, Volume Pricing
</details>

---

### Câu hỏi 27
Tính năng nào của AWS Organizations cho phép bạn tạo chính sách ngăn chặn các tài khoản thành viên tự ý rời khỏi tổ chức (Organization)?

A. IAM Policy  
B. Service Control Policy (SCP)  
C. Resource Control Policy  
D. Organizational Lock  

<details>
<summary>Xem đáp án & giải thích</summary>

**Đáp án: B**

**Giải thích:**
- Bạn có thể tạo một **Service Control Policy (SCP)** với hiệu ứng `Deny` đối với hành động `organizations:LeaveOrganization` và áp dụng cho các tài khoản thành viên hoặc OU.
- Khi đó, quản trị viên của tài khoản thành viên sẽ không thể tự ý rời khỏi tổ chức của doanh nghiệp.

**Tài liệu tham khảo:** Service Control Policies, Organization Governance
</details>

---

## Tổng kết kiến thức Module 01

- **Tổng số câu hỏi**: 27 câu bao quát trọn vẹn Domain Fundamentals.
- **Trọng tâm đề thi SAA-C03 cần nhớ kỹ**:
  1. Phân biệt rõ **Region** (Vùng), **Availability Zone - AZ** (Vùng khả dụng), **Edge Location** (Điểm biên) và **Local Zones**.
  2. Nắm vững **6 trụ cột Well-Architected Framework** (OSCRPS).
  3. Ranh giới giữa khách hàng và AWS trong **Shared Responsibility Model**.
  4. **SCPs trong AWS Organizations**: Không cấp thêm quyền, chỉ dùng để giới hạn trần quyền; không ảnh hưởng Management Account.
  5. Khi nào chọn **Control Tower** (Tự động, Best Practices) vs **Organizations** thủ công.
  6. Dùng **AWS RAM** để chia sẻ VPC Subnets giữa các tài khoản để tiết kiệm chi phí và quản lý tập trung.
  7. **Consolidated Billing** giúp cộng dồn lưu lượng để hưởng giá chiết khấu rẻ hơn (Volume Discount).
