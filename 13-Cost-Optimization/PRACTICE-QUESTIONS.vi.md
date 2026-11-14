# Tối Ưu Hóa Chi Phí (Cost Optimization) - Câu Hỏi Luyện Tập

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi luyện tập nguyên bản** được biên soạn cho mục đích học tập dựa trên tài liệu AWS. Đây **KHÔNG phải là đề thi thật** từ kỳ thi chứng chỉ của AWS.

## Bộ Câu Hỏi Chuẩn Kỳ Thi (SAA-C03)

---

### Câu Hỏi 1
Một công ty có một ứng dụng web chạy trên 20 phiên bản EC2 hoạt động liên tục 24/7 với mức tải ổn định. Các máy chủ này đã vận hành được 2 năm và dự kiến sẽ tiếp tục chạy thêm ít nhất 2 năm nữa. Mô hình định giá nào mang lại HIỆU QUẢ CHI PHÍ CAO NHẤT?

A. Phiên bản On-Demand  
B. Reserved Instances kỳ hạn 1 năm với hình thức thanh toán No Upfront  
C. Reserved Instances kỳ hạn 3 năm với hình thức thanh toán All Upfront  
D. Spot Instances  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Khối lượng công việc ổn định (steady-state) chạy liên tục 24/7 là đối tượng lý tưởng nhất cho Reserved Instances (RI).
- Kỳ hạn cam kết 3 năm mang lại mức chiết khấu cao nhất (lên tới 72% so với On-Demand).
- Tùy chọn thanh toán trả trước toàn bộ (All Upfront) mang lại mức tiết kiệm tối đa so với Partial hoặc No Upfront.
- Do công ty dự kiến tiếp tục chạy ít nhất 2 năm nữa nên cam kết 3 năm hoàn toàn hợp lý về mặt kinh tế.
- On-Demand là phương án đắt đỏ nhất.
- Spot Instances không phù hợp cho ứng dụng web sản xuất vì có thể bị ngắt quãng bất ngờ.
- RI kỳ hạn 1 năm có mức giảm giá thấp hơn đáng kể so với 3 năm.

**Tài liệu tham khảo:** Reserved Instances, Cost Optimization
</details>

---

### Câu Hỏi 2
Một công ty chạy các tác vụ xử lý theo lô (batch processing) có khả năng chịu lỗi: khi bị gián đoạn, công việc có thể phục hồi và tiếp tục mà không làm mất mát dữ liệu. Các công việc này thường chạy từ 4 đến 6 giờ mỗi ngày. Lựa chọn tính toán nào mang lại HIỆU QUẢ CHI PHÍ CAO NHẤT?

A. Phiên bản On-Demand  
B. Reserved Instances  
C. Spot Instances  
D. Dedicated Hosts  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- Spot Instances giúp tiết kiệm tới 90% chi phí so với giá On-Demand.
- Xử lý theo lô có khả năng chịu lỗi (fault-tolerant) và lưu điểm kiểm soát (checkpointing) là trường hợp sử dụng kinh điển và hoàn hảo nhất cho Spot.
- On-Demand có chi phí quá đắt cho nhu cầu này.
- Reserved Instances yêu cầu cam kết liên tục 1-3 năm, gây lãng phí lớn vì tác vụ chỉ chạy 4-6 giờ/ngày.
- Dedicated Hosts là phương án tốn kém nhất.

**Tài liệu tham khảo:** Spot Instances, Fault-Tolerant Workloads
</details>

---

### Câu Hỏi 3
Một kiến trúc sư giải pháp cần giảm thiểu chi phí lưu trữ S3 cho 500 TB dữ liệu log. Các bản ghi log cũ hơn 30 ngày rất hiếm khi được truy cập nhưng bắt buộc phải lưu giữ trong vòng 7 năm để tuân thủ quy định pháp lý. Phương án nào nên được thực hiện?

A. Giữ nguyên toàn bộ dữ liệu trong lớp lưu trữ S3 Standard  
B. Sử dụng S3 Lifecycle Policies để tự động chuyển dữ liệu sang S3 Glacier Deep Archive sau 30 ngày  
C. Xóa bỏ toàn bộ log sau 30 ngày  
D. Áp dụng S3 Intelligent-Tiering cho toàn bộ dữ liệu  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- S3 Glacier Deep Archive là lớp lưu trữ có chi phí rẻ nhất trên AWS (~$0.00099/GB/tháng, tức khoảng $1/TB/tháng).
- S3 Lifecycle Policies tự động chuyển các đối tượng sang lớp lưu trữ rẻ hơn theo thời gian mà không cần can thiệp thủ công.
- Đáp ứng trọn vẹn yêu cầu lưu trữ tuân thủ 7 năm với chi phí thấp nhất.
- S3 Standard có giá tới $0.023/GB/tháng (đắt gấp 23 lần so với Deep Archive).
- Xóa log sau 30 ngày vi phạm yêu cầu tuân thủ pháp lý.
- S3 Intelligent-Tiering vẫn có mức phí lưu trữ và phí giám sát cao hơn nhiều so với Deep Archive khi dữ liệu hoàn toàn là dữ liệu lưu trữ lạnh (cold archive).

**Bài toán tiết kiệm:** 500 TB × ($0.023 - $0.00099) × 12 tháng = Tiết kiệm khoảng ~$132.000 USD/năm.

**Tài liệu tham khảo:** S3 Lifecycle Policies, S3 Glacier Deep Archive
</details>

---

### Câu Hỏi 4
Một ứng dụng sử dụng hỗn hợp nhiều loại phiên bản EC2 (thuộc các họ máy và kích thước khác nhau) trên nhiều Region, kết hợp với AWS Fargate và AWS Lambda. Mức độ sử dụng nhìn chung ổn định và có thể dự báo được. Mô hình định giá nào mang lại SỰ LINH HOẠT VÀ TIẾT KIỆM TỐT NHẤT?

A. EC2 Reserved Instances  
B. Compute Savings Plans  
C. EC2 Instance Savings Plans  
D. On-Demand Instances  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Compute Savings Plans là mô hình cam kết linh hoạt nhất của AWS, áp dụng tự động cho EC2 (mọi họ máy, kích thước, OS, Region), AWS Fargate và AWS Lambda.
- Cung cấp mức giảm giá lên tới 66% so với On-Demand.
- Tự động áp dụng mức chiết khấu vào các tài nguyên đủ điều kiện mà không cần can thiệp đổi cấu hình.
- EC2 RIs và EC2 Instance Savings Plans chỉ áp dụng cho EC2 và bị bó hẹp trong một họ máy hoặc Region cụ thể, không bao gồm Fargate và Lambda.

**Tài liệu tham khảo:** Compute Savings Plans, Flexible Pricing
</details>

---

### Câu Hỏi 5
Một công ty muốn xác định những phiên bản EC2 nào đang bị thừa thãi công suất (underutilized) để hạ cấu hình (downsize) nhằm tiết kiệm chi phí. Công cụ AWS nào cung cấp khuyến nghị này?

A. AWS Budgets  
B. AWS Cost Explorer với tính năng Right-Sizing Recommendations  
C. AWS Trusted Advisor  
D. Cả B và C  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: D**

**Giải thích:**
- Cả AWS Cost Explorer (Right-Sizing Recommendations) và AWS Trusted Advisor đều phân tích các chỉ số CloudWatch (CPU, RAM, Network) để phát hiện các instance hoạt động dưới công suất.
- Cả hai công cụ đều đưa ra gợi ý chuyển đổi sang cỡ máy nhỏ hơn và ước tính số tiền tiết kiệm được mỗi tháng.
- AWS Budgets dùng để thiết lập hạn mức chi tiêu và cảnh báo, không phân tích chỉ số sử dụng phần cứng.

**Tài liệu tham khảo:** Cost Explorer, Trusted Advisor, Right-Sizing
</details>

---

### Câu Hỏi 6
Một nhóm phát triển phần mềm chỉ sử dụng các máy chủ EC2 từ thứ Hai đến thứ Sáu, trong khung giờ từ 9 giờ sáng đến 6 giờ chiều. Các máy chủ hoàn toàn nhàn rỗi ngoài giờ làm việc. Phương pháp nào mang lại HIỆU QUẢ CHI PHÍ CAO NHẤT?

A. Mua các phiên bản Reserved Instances  
B. Chuyển sang sử dụng Spot Instances  
C. Sử dụng AWS Instance Scheduler để tự động tắt (stop) các máy chủ ngoài giờ hành chính  
D. Yêu cầu lập trình viên tự tắt máy thủ công hàng ngày  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- AWS Instance Scheduler tự động lập lịch bật/tắt (start/stop) các instance EC2 và RDS theo khung giờ cài đặt trước.
- Chỉ chạy 45 giờ/tuần thay vì 168 giờ giúp tiết kiệm tới ~73% chi phí tính toán mà không cần con người can thiệp.
- Reserved Instances vẫn tính tiền liên tục 24/7 bất kể máy chủ đang chạy hay tắt.
- Spot Instances có thể bị gián đoạn bất ngờ ngay trong giờ làm việc, gây ảnh hưởng tiến độ phát triển.
- Thao tác thủ công rất dễ bị quên và gây lãng phí.

**Tài liệu tham khảo:** Instance Scheduler, Cost Optimization
</details>

---

### Câu Hỏi 7
Một doanh nghiệp sở hữu nhiều tài khoản AWS và muốn nhận được chiết khấu theo khối lượng sử dụng lớn (volume discounts) cũng như hợp nhất việc thanh toán về một hóa đơn duy nhất. Họ nên triển khai giải pháp nào?

A. AWS Budgets  
B. AWS Cost Explorer  
C. AWS Organizations với tính năng Consolidated Billing  
D. AWS Marketplace  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- AWS Organizations với tính năng Hóa đơn hợp nhất (Consolidated Billing) cho phép gộp mức sử dụng của tất cả các tài khoản thành viên.
- Nhờ gộp tổng dung lượng lưu trữ S3 hoặc truyền dữ liệu, doanh nghiệp sẽ sớm chạm tới các mức bậc thang giá rẻ hơn (Volume Discounts).
- Cung cấp một hóa đơn duy nhất hàng tháng cho toàn bộ tổ chức.
- Cho phép chia sẻ lợi ích của Reserved Instances và Savings Plans giữa các tài khoản trong tổ chức.
- Cost Explorer và Budgets chỉ là các công cụ báo cáo và giám sát.

**Tài liệu tham khảo:** AWS Organizations, Consolidated Billing
</details>

---

### Câu Hỏi 8
Một ứng dụng lưu trữ 1 PB dữ liệu trên S3 với mô hình truy cập hoàn toàn không thể đoán trước. Một số đối tượng được truy cập rất thường xuyên, trong khi nhiều đối tượng khác hiếm khi được đọc. Giải pháp lưu trữ nào mang lại HIỆU QUẢ CHI PHÍ TỐI ƯU NHẤT?

A. Lưu trữ toàn bộ đối tượng trong S3 Standard  
B. Sử dụng lớp lưu trữ S3 Intelligent-Tiering  
C. Phân loại và di chuyển đối tượng thủ công giữa các lớp lưu trữ  
D. Lưu trữ toàn bộ đối tượng trong S3 Glacier  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- S3 Intelligent-Tiering được thiết kế riêng cho các tập dữ liệu có mô hình truy cập biến động hoặc không xác định trước.
- Tự động di chuyển dữ liệu giữa hai tầng Frequent Access và Infrequent Access (và các tầng Archive tùy chọn) dựa trên tần suất truy cập thực tế mà không cần cấu hình vòng đời phức tạp.
- Không thu phí truy xuất dữ liệu (no retrieval fees).
- S3 Standard sẽ gây lãng phí chi phí lưu trữ cho lượng lớn dữ liệu ít truy cập.
- Quản lý thủ công 1 PB dữ liệu là bất khả thi và tốn công vận hành.
- S3 Glacier có độ trễ truy xuất tính bằng phút/giờ, không thể đáp ứng cho các đối tượng cần đọc thường xuyên.

**Tài liệu tham khảo:** S3 Intelligent-Tiering, Unknown Access Patterns
</details>

---

### Câu Hỏi 9
Một công ty muốn dự báo chi phí AWS của họ trong 6 tháng tiếp theo dựa trên xu hướng sử dụng hiện tại. Họ nên sử dụng công cụ nào?

A. AWS Budgets  
B. AWS Cost Explorer với tính năng Forecasting (Dự báo)  
C. AWS Trusted Advisor  
D. AWS Cost and Usage Report  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- AWS Cost Explorer cung cấp tính năng dự báo chi phí (Cost Forecasting) lên tới 12 tháng tiếp theo.
- Thuật toán Machine Learning dựa trên lịch sử chi tiêu thực tế để đưa ra mô hình dự báo với khoảng tin cậy 80%.
- Hiển thị trực quan qua biểu đồ tương tác.
- AWS Budgets chỉ cảnh báo khi dự báo vượt ngưỡng ngân sách đã cài đặt, không phải công cụ khám phá biểu đồ dự báo.
- Trusted Advisor đưa ra các khuyến nghị tối ưu, không vẽ biểu đồ dự báo xu hướng.

**Tài liệu tham khảo:** Cost Explorer, Cost Forecasting
</details>

---

### Câu Hỏi 10
Một công ty có 50 máy chủ m5.large chạy liên tục tại Region us-east-1 với mức tải không thay đổi. Họ muốn mua Reserved Instances. Lựa chọn nào sau đây mang lại MỨC CHIẾT KHẤU CAO NHẤT?

A. Standard RI, kỳ hạn 1 năm, hình thức No Upfront  
B. Standard RI, kỳ hạn 3 năm, hình thức All Upfront  
C. Convertible RI, kỳ hạn 3 năm, hình thức All Upfront  
D. Convertible RI, kỳ hạn 1 năm, hình thức Partial Upfront  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Standard RI luôn có tỷ lệ chiết khấu cao hơn Convertible RI (lên tới 72% so với tối đa 54%).
- Kỳ hạn 3 năm luôn có chiết khấu cao hơn kỳ hạn 1 năm.
- Hình thức thanh toán trả trước toàn bộ (All Upfront) luôn có chiết khấu cao nhất so với Partial Upfront và No Upfront.
- Vì vậy, combo: **Standard RI + 3 năm + All Upfront** là lựa chọn đem lại mức tiết kiệm phần trăm lớn nhất.

**Tài liệu tham khảo:** Reserved Instances, Discount Maximization
</details>

---

### Câu Hỏi 11
Một cơ sở dữ liệu Amazon RDS chạy liên tục nhưng chỉ thực sự cần tính năng Multi-AZ trong giờ hành chính để đảm bảo tính sẵn sàng cao. Chi phí có thể được tối ưu hóa như thế nào?

A. Không thể thực hiện; Multi-AZ là cấu hình cố định không thể bật/tắt  
B. Tắt Multi-AZ ngoài giờ hành chính và bật lại trước khi bắt đầu giờ làm việc  
C. Chuyển sang sử dụng Aurora Serverless  
D. Sử dụng Read Replicas thay thế cho Multi-AZ  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Cấu hình Multi-AZ của Amazon RDS có thể được bật hoặc tắt bất kỳ lúc nào bằng cách sửa đổi cấu hình DB Instance (sẽ có thời gian gián đoạn ngắn khi chuyển đổi).
- Đối với các môi trường không phải production trọng yếu, việc tắt Multi-AZ ngoài giờ làm việc giúp giảm ngay ~50% chi phí instance trong khoảng thời gian đó.
- Thao tác này có thể tự động hóa bằng script AWS CLI gọi qua Lambda và EventBridge.
- Read Replicas không hỗ trợ tự động failover đồng bộ như Multi-AZ.

**Tài liệu tham khảo:** RDS Multi-AZ, Cost Optimization
</details>

---

### Câu Hỏi 12
Một doanh nghiệp muốn theo dõi và phân bổ chi phí chi tiết theo từng phòng ban (Engineering, Marketing, Finance). Họ nên triển khai giải pháp nào?

A. Tạo tài khoản AWS riêng biệt cho từng phòng ban  
B. Gắn thẻ phân bổ chi phí (Cost Allocation Tags) cho tài nguyên và kích hoạt chúng trong Billing console  
C. Sử dụng các AWS Region khác nhau cho từng phòng ban  
D. Tạo các VPC riêng biệt cho từng phòng ban  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Cost Allocation Tags cho phép phân bổ và theo dõi chi phí theo các tiêu chí quản trị nội bộ tùy biến (như `Department=Engineering`).
- Sau khi gắn tag lên tài nguyên, bạn bắt buộc phải **kích hoạt (Activate)** các tag này trong AWS Billing Console.
- Sau khi kích hoạt, chi phí có thể được lọc và nhóm theo từng phòng ban trong AWS Cost Explorer và CUR.
- Tạo nhiều tài khoản AWS riêng biệt chỉ để theo dõi chi phí phát sinh gánh nặng quản trị không cần thiết.
- Region và VPC không hỗ trợ phân tách báo cáo hóa đơn tài chính.

**Tài liệu tham khảo:** Cost Allocation Tags, Cost Tracking
</details>

---

### Câu Hỏi 13
Một hàm AWS Lambda được cấu hình dung lượng bộ nhớ là 3008 MB nhưng trong thực tế chỉ sử dụng tối đa 512 MB. Hàm này được gọi 10 triệu lần mỗi tháng. Cần làm gì để tối ưu hóa chi phí?

A. Tăng dung lượng bộ nhớ lên 10 GB  
B. Giảm dung lượng bộ nhớ được cấp phát xuống mức 512 MB  
C. Chuyển hàm sang chạy trên máy chủ EC2  
D. Giữ nguyên cấu hình hiện tại  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Chi phí thực thi của AWS Lambda được tính dựa trên số lượng GB-giây (Dung lượng RAM cấp phát × Thời gian thực thi).
- Việc cấp phát 3008 MB RAM trong khi mã nguồn chỉ tiêu thụ 512 MB gây lãng phí chi phí tính toán gần 6 lần.
- Điều chỉnh dung lượng RAM về 512 MB (Right-sizing) giúp cắt giảm chi phí tức thì ~5.8 lần mà không ảnh hưởng đến khả năng chạy của ứng dụng.
- Chuyển sang EC2 phát sinh chi phí duy trì máy chủ 24/7 và gánh nặng quản lý hạ tầng.

**Tài liệu tham khảo:** Lambda Pricing, Right-Sizing
</details>

---

### Câu Hỏi 14
Một công ty có các gói Reserved Instances sắp hết hạn. Họ muốn đánh giá xem có nên gia hạn tiếp hay không dựa trên tỷ lệ sử dụng thực tế của các gói này. Tính năng nào trong Cost Explorer hỗ trợ quyết định này?

A. Dự báo chi phí (Cost forecasting)  
B. Báo cáo tỷ lệ khai thác Reserved Instance (RI Utilization Report)  
C. Báo cáo đề xuất điều chỉnh quy mô (Right-sizing recommendations)  
D. Báo cáo đề xuất Savings Plans  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Báo cáo RI Utilization trong AWS Cost Explorer thể hiện chi tiết tỷ lệ phần trăm thời gian các gói Reserved Instances đã mua thực sự được áp dụng cho các instance đang chạy.
- Nếu tỷ lệ sử dụng cao (>80-90%), công ty nên tiếp tục gia hạn. Nếu tỷ lệ thấp, cần giảm số lượng mua hoặc chuyển sang Savings Plans.
- Báo cáo RI Coverage cũng cho biết bao nhiêu phần trăm tổng số giờ chạy thực tế được chi trả bằng RI.

**Tài liệu tham khảo:** Reserved Instance Utilization, Cost Explorer
</details>

---

### Câu Hỏi 15
Chi phí truyền dữ liệu (Data Transfer) đang tăng rất cao đối với một ứng dụng web phục vụ tải các tệp tĩnh cho người dùng trên toàn thế giới. Có thể áp dụng biện pháp nào để giảm chi phí truyền dữ liệu ra Internet?

A. Bật tính năng S3 Transfer Acceleration  
B. Sử dụng Amazon CloudFront làm mạng phân phối nội dung CDN  
C. Chuyển toàn bộ dữ liệu sang lưu trữ trên Glacier  
D. Nâng cấp phiên bản EC2 lên cỡ lớn hơn  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Amazon CloudFront lưu cache nội dung tại các Edge Location gần người dùng, giảm số lượng request và dung lượng phải truyền từ máy chủ gốc (S3/EC2).
- Cước phí truyền dữ liệu ra ngoài Internet (Data Transfer Out) từ CloudFront rẻ hơn so với truyền trực tiếp từ S3/EC2 ra Internet.
- Hơn nữa, việc truyền dữ liệu từ S3/EC2 sang CloudFront là **hoàn toàn MIỄN PHÍ**.
- S3 Transfer Acceleration tăng tốc độ tải lên qua CloudFront Edge nhưng phát sinh thêm phụ phí, không giúp giảm chi phí.

**Tài liệu tham khảo:** CloudFront, Data Transfer Costs
</details>

---

### Câu Hỏi 16
Một công ty muốn đặt hạn mức ngân sách hàng tháng là 10.000 USD và nhận được email cảnh báo khi chi phí đạt 80% và 100% ngân sách. Dịch vụ AWS nào nên được sử dụng?

A. AWS Cost Explorer  
B. AWS Budgets  
C. CloudWatch Alarms  
D. AWS Trusted Advisor  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- AWS Budgets cho phép tạo các ngân sách chi phí tùy chỉnh theo tháng, quý hoặc năm.
- Hỗ trợ cài đặt các ngưỡng cảnh báo (ví dụ: 80%, 100%) dựa trên chi phí thực tế phát sinh hoặc chi phí dự báo.
- Tự động gửi thông báo qua email hoặc chủ đề Amazon SNS khi chạm ngưỡng.
- Cost Explorer dùng để phân tích và xem biểu đồ, không gửi cảnh báo ngân sách tự động.
- CloudWatch Alarms giám sát chỉ số tài nguyên, không giám sát hóa đơn chi phí tổng thể của tài khoản.

**Tài liệu tham khảo:** AWS Budgets, Cost Alerts
</details>

---

### Câu Hỏi 17
Một công ty đang sở hữu cả các gói Convertible Reserved Instances và Standard Reserved Instances. Do kiến trúc ứng dụng thay đổi, họ cần đổi sang một họ máy chủ EC2 hoàn toàn khác. Gói RI nào có thể thực hiện được việc chuyển đổi họ máy?

A. Chỉ có Standard RIs  
B. Chỉ có Convertible RIs  
C. Cả hai loại đều có thể đổi họ máy  
D. Cả hai loại đều không thể thay đổi  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Convertible Reserved Instances cho phép người dùng chuyển đổi linh hoạt sang họ máy mới (instance family), hệ điều hành mới hoặc tenancy mới với điều kiện giá trị gói mới phải bằng hoặc lớn hơn gói cũ.
- Standard RIs không cho phép thay đổi họ máy (chỉ cho phép thay đổi kích thước máy trong cùng một họ đối với Regional RI).
- Đổi lại, Convertible RI có mức chiết khấu thấp hơn Standard RI (tối đa ~54% so với ~72%).

**Tài liệu tham khảo:** Reserved Instances, Convertible vs Standard
</details>

---

### Câu Hỏi 18
Một cơ sở dữ liệu yêu cầu hiệu năng đọc/ghi ổn định ở mức 3.000 IOPS. Hiện tại ổ đĩa đang dùng loại EBS GP3 với cấu hình được cấp phát là 16.000 IOPS. Cần thực hiện thao tác gì để tối ưu hóa chi phí mà vẫn đảm bảo hiệu năng yêu cầu?

A. Chuyển đổi ổ đĩa về loại GP2  
B. Giảm mức IOPS được cấp phát trên ổ đĩa GP3 hiện tại xuống còn 3.000 IOPS  
C. Chuyển đổi ổ đĩa sang loại Magnetic (chuẩn từ tính)  
D. Giữ nguyên cấu hình hiện tại  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Ổ đĩa GP3 cho phép cấu hình độc lập dung lượng lưu trữ, IOPS và Throughput mà không bị ràng buộc vào kích thước ổ đĩa.
- GP3 miễn phí sẵn 3.000 IOPS và 125 MB/s cơ sở trong giá lưu trữ; cấp phát 16.000 IOPS đồng nghĩa với việc đang trả tiền mua thêm 13.000 IOPS không cần thiết.
- Hạ mức IOPS về đúng 3.000 giúp loại bỏ hoàn toàn chi phí IOPS phụ trội trong khi vẫn đáp ứng 100% hiệu năng nghiệp vụ đòi hỏi.
- Chuyển sang GP2 sẽ kém linh hoạt hơn và đắt hơn 20% so với GP3.

**Tài liệu tham khảo:** EBS GP3, Cost Optimization
</details>

---

### Câu Hỏi 19
Một công ty muốn rà soát và phát hiện các ổ đĩa EBS không còn được gắn vào bất kỳ máy chủ nào (unattached volumes) cũng như các bản chụp EBS Snapshots cũ để xóa bớt nhằm giảm chi phí. Công cụ nào có thể hỗ trợ việc này?

A. Chỉ có AWS Trusted Advisor  
B. Chỉ có AWS Cost Explorer  
C. Kết hợp giữa AWS Trusted Advisor và custom scripts / AWS Config  
D. AWS Budgets  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

**Giải thích:**
- AWS Trusted Advisor cung cấp hạng mục kiểm tra Underutilized Resources, tự động liệt kê các ổ đĩa EBS chưa gắn kết (Unattached EBS Volumes).
- Kết hợp với AWS Config Rules hoặc Lambda scripts tùy chỉnh để quét và xác định các bản EBS Snapshots đã quá cũ hoặc thuộc về các ổ đĩa đã bị xóa.
- Giải pháp kết hợp này mang lại khả năng dọn dẹp tài nguyên rác toàn diện nhất.

**Tài liệu tham khảo:** Trusted Advisor, Resource Cleanup
</details>

---

### Câu Hỏi 20
Một công ty vận hành một ứng dụng web có lưu lượng truy cập bất thường, có thể tăng vọt gấp 10 lần ngay lập tức. Họ muốn tối thiểu hóa chi phí hạ tầng nhưng vẫn đảm bảo hiệu năng và tính ổn định. Kiến trúc nào nên được sử dụng?

A. Duy trì một số lượng lớn cố định các phiên bản EC2 On-Demand  
B. Cấu hình EC2 Auto Scaling với chính sách Target Tracking kết hợp Spot Instances cho phần tải mở rộng  
C. Mua các phiên bản Reserved Instances kích thước lớn  
D. Điều chỉnh quy mô thủ công dựa trên cảnh báo CloudWatch  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Auto Scaling tự động tăng giảm số lượng instance theo tải thực tế, giúp loại bỏ lãng phí tài nguyên khi lưu lượng giảm.
- Target Tracking duy trì chỉ số hiệu năng ổn định (ví dụ: giữ CPU ở mức 50%).
- Sử dụng mô hình kết hợp: On-Demand cho phần tải cơ sở (baseline) và Spot Instances cho phần mở rộng đột biến (spikes) giúp tiết kiệm tới 90% chi phí cho năng lực tính toán bổ sung.
- Giữ cố định công suất lớn sẽ gây lãng phí ngân sách khổng lồ trong các khung giờ vắng khách.

**Tài liệu tham khảo:** Auto Scaling, Spot Instances, Cost Optimization
</details>

---

## Tóm Tắt Ôn Tập

### Các Khái Niệm Cốt Lõi Đã Kiểm Tra:
1. **Các Mô Hình Định Giá EC2**: On-Demand (ngắn hạn), Reserved Instances (cố định), Savings Plans (linh hoạt), Spot (rẻ nhất tới 90%).
2. **Reserved Instances**: Standard RI (giảm tới 72%, bán được trên Marketplace) vs Convertible RI (giảm tới 54%, đổi được họ máy).
3. **Savings Plans**: Compute Savings Plans (EC2, Fargate, Lambda đa Region) vs EC2 Instance Savings Plans.
4. **Spot Instances**: Tiết kiệm tới 90%, có thông báo trước 2 phút, cực kỳ thích hợp cho xử lý theo lô (batch) và big data.
5. **Tối Ưu Lưu Trữ S3**: Chuyển dữ liệu cũ sang S3 Glacier Deep Archive qua Lifecycle Rules; dùng S3 Intelligent-Tiering khi không rõ mô hình truy cập.
6. **Công Cụ Quản Lý Chi Phí**: Cost Explorer (soi quá khứ, dự báo tương lai), AWS Budgets (đặt hạn mức, cảnh báo), Compute Optimizer (ML right-sizing).
7. **Cost Allocation Tags**: Gắn nhãn phân bổ chi phí theo dự án/phòng ban và **bắt buộc phải kích hoạt trong Billing Console**.
8. **Hóa Đơn Hợp Nhất (Consolidated Billing)**: Gộp mức sử dụng của tổ chức trong AWS Organizations để hưởng chiết khấu bậc thang và dùng chung RI/SP.
9. **Cắt Giảm Chi Phí Mạng**: Đặt CloudFront phía trước S3 để giảm cước Data Transfer Out; dùng VPC Gateway Endpoints để tránh cước NAT Gateway.
10. **Tắt Tài Nguyên Nhàn Rỗi**: Dùng Instance Scheduler tự động tắt máy chủ môi trường Dev ngoài giờ hành chính (tiết kiệm ~73%).

### Mẹo Thi Cần Nhớ:
- ✅ Tải chạy ổn định 24/7 trong 1-3 năm → Chọn Reserved Instances hoặc Savings Plans.
- ✅ Tác vụ chịu lỗi, xử lý lô đêm, restart được → Chọn Spot Instances (tiết kiệm 90%).
- ✅ Kết hợp nhiều loại compute (EC2, Fargate, Lambda) xuyên Region → Chọn Compute Savings Plans.
- ✅ Môi trường Dev/Test nhàn rỗi ngoài giờ → Dùng AWS Instance Scheduler để tự động Stop máy.
- ✅ Dữ liệu log lưu 7 năm ít đọc → S3 Glacier Deep Archive ($1/TB/tháng).
- ✅ Dữ liệu không đoán trước tần suất truy cập → S3 Intelligent-Tiering.
- ✅ Muốn nhận email cảnh báo khi chi phí vượt ngưỡng → Dùng AWS Budgets.
- ✅ Phân loại chi phí theo dự án → Dùng Cost Allocation Tags (nhớ kích hoạt).
- ✅ Tìm máy chủ thừa cấu hình để downsize → Dùng AWS Compute Optimizer / Cost Explorer Right-Sizing.
- ✅ Giảm cước truyền dữ liệu S3 ra toàn cầu → Dùng Amazon CloudFront.
