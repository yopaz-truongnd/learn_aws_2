# Dịch Vụ Phân Tích Dữ Liệu (Analytics Services) - Câu Hỏi Luyện Tập

> **⚠️ TUYÊN BỐ MIỄN TRỪ TRÁCH NHIỆM:** Đây là **bộ câu hỏi luyện tập nguyên bản** được biên soạn cho mục đích học tập dựa trên tài liệu AWS. Đây **KHÔNG phải là đề thi thật** từ kỳ thi chứng chỉ của AWS.

## Bộ Câu Hỏi Chuẩn Kỳ Thi (SAA-C03)

---

### Câu Hỏi 1
Một công ty lưu trữ log ứng dụng trong Amazon S3 dưới định dạng CSV. Một chuyên viên phân tích dữ liệu cần chạy các truy vấn SQL tùy biến (ad-hoc) trên dữ liệu này mà không muốn phải thiết lập hay quản lý hạ tầng máy chủ. Dịch vụ AWS nào nên được sử dụng?

A. Amazon EMR  
B. Amazon Athena  
C. Amazon Redshift  
D. AWS Glue  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Athena hoàn toàn serverless và hỗ trợ truy vấn dữ liệu trực tiếp trên S3 bằng cú pháp SQL tiêu chuẩn.
- Không có máy chủ hay hạ tầng cần quản trị.
- Chi phí tính theo từng câu truy vấn (dựa trên số TB dữ liệu được quét).
- Rất hoàn hảo cho các truy vấn ad-hoc khám phá dữ liệu.
- EMR đòi hỏi phải quản lý cụm EC2 (cluster).
- Redshift yêu cầu thiết lập và quản lý kho dữ liệu (data warehouse).
- Glue phục vụ chính cho ETL, không chuyên cho truy vấn SQL tương tác.

**Tài liệu tham khảo:** Amazon Athena, Serverless Analytics
</details>

---

### Câu Hỏi 2
Một kiến trúc sư giải pháp muốn tối ưu chi phí cho các truy vấn Athena trên tập dữ liệu lớn lưu trữ tại S3. Hiện tại dữ liệu đang ở định dạng CSV và mỗi truy vấn đều quét qua toàn bộ tập dữ liệu. Biện pháp nào nên được thực hiện để tối ưu hóa chi phí?

A. Tăng thời gian chờ truy vấn (query timeout) của Athena  
B. Chuyển đổi dữ liệu sang định dạng Parquet và phân vùng (partition) theo các trường dữ liệu thường được lọc  
C. Chuyển toàn bộ dữ liệu sang Amazon Redshift  
D. Bật tính năng S3 Versioning  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Athena tính phí dựa trên số TB dữ liệu được quét ($5/TB).
- Parquet là định dạng lưu trữ dạng cột (columnar format), giúp giảm dung lượng quét từ 30-90% vì chỉ đọc các cột cần thiết.
- Phân vùng (Partitioning) giới hạn phạm vi quét chỉ trong các thư mục/phân vùng liên quan (ví dụ: theo ngày, tháng, khu vực).
- Cả hai tối ưu này giúp giảm mạnh lượng dữ liệu quét và tiết kiệm chi phí tối đa.
- Tăng timeout không giúp giảm dung lượng quét.
- Redshift phát sinh chi phí duy trì hạ tầng cụm.
- S3 Versioning quản lý phiên bản, không ảnh hưởng đến hiệu năng truy vấn.

**Tài liệu tham khảo:** Athena Performance Optimization, Columnar Formats
</details>

---

### Câu Hỏi 3
Một ứng dụng phân tích thời gian thực cần tiếp nhận dữ liệu clickstream từ trang web, xử lý với logic nghiệp vụ tùy biến và lưu trữ kết quả vào DynamoDB. Dịch vụ AWS nào nên được dùng để tiếp nhận dữ liệu (ingestion)?

A. Amazon Kinesis Data Streams  
B. Amazon Kinesis Data Firehose  
C. Amazon SQS  
D. AWS DataSync  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- Kinesis Data Streams được thiết kế để thu thập và truyền phát dữ liệu thời gian thực (real-time streaming) với khả năng xử lý tùy biến cao.
- Hỗ trợ các consumer tùy chỉnh đa dạng (Lambda, EC2, KCL).
- Đảm bảo độ trễ thấp ở mức mili-giây.
- Firehose chủ yếu dùng để nạp và tải dữ liệu lên các đích cố định (S3, Redshift, OpenSearch,...).
- SQS là hàng đợi thông điệp (message queue), không phải dịch vụ streaming analytics chuyên dụng.
- DataSync dùng để đồng bộ và truyền tệp tin.

**Tài liệu tham khảo:** Kinesis Data Streams, Real-Time Processing
</details>

---

### Câu Hỏi 4
Một công ty muốn nạp dữ liệu truyền phát từ cảm biến IoT vào Amazon S3 để phân tích với gánh nặng vận hành tối thiểu. Dữ liệu cần được nạp theo đợt mỗi 5 phút một lần và được nén lại. Dịch vụ nào là PHÙ HỢP NHẤT?

A. Amazon Kinesis Data Streams kết hợp với Lambda  
B. Amazon Kinesis Data Firehose  
C. Amazon SQS kết hợp với Lambda  
D. AWS IoT Core kết hợp ứng dụng tùy chỉnh  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Kinesis Data Firehose là dịch vụ fully managed, hoàn toàn không cần quản lý máy chủ.
- Tự động gom đợt và nạp trực tiếp vào S3.
- Hỗ trợ nén dữ liệu tích hợp sẵn (GZIP, Snappy, Zip).
- Cho phép cấu hình khoảng đệm (buffer interval) từ 60 đến 900 giây (5 phút = 300 giây).
- Tốn ít công sức vận hành nhất.
- Data Streams đòi hỏi phải viết và bảo trì ứng dụng consumer.
- SQS và ứng dụng tùy biến làm tăng độ phức tạp vận hành không cần thiết.

**Tài liệu tham khảo:** Kinesis Data Firehose, Serverless Data Loading
</details>

---

### Câu Hỏi 5
Một truy vấn Athena đang quét tới 10 TB dữ liệu nhưng thực tế chỉ cần các bản ghi trong tháng trước. Cấu trúc thư mục bucket S3 đã được sắp xếp sẵn theo năm, tháng và ngày. Hiệu năng và chi phí truy vấn có thể được cải thiện như thế nào?

A. Sử dụng S3 Select để lọc dữ liệu  
B. Tạo bảng phân vùng (partitioned table) trong Athena và truy vấn theo các phân vùng cụ thể  
C. Bật S3 Intelligent-Tiering  
D. Sử dụng Athena workgroups  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Phân vùng (Partitioning) cho phép các truy vấn chỉ quét đúng các phân vùng dữ liệu thích hợp.
- Mệnh đề WHERE lọc theo các khóa phân vùng (ví dụ: `WHERE year='2024' AND month='01'`) sẽ bỏ qua toàn bộ dữ liệu của các năm/tháng khác.
- Giảm đột biến lượng dữ liệu quét và cắt giảm chi phí tương ứng.
- S3 Select giảm lưu lượng truyền nhưng không hoạt động trực tiếp với kiến trúc bảng Athena.
- Intelligent-Tiering tối ưu chi phí lưu trữ S3, không tối ưu truy vấn Athena.
- Workgroups dùng để phân chia chi phí và giới hạn định mức, không tự động tối ưu quét dữ liệu.

**Tài liệu tham khảo:** Athena Partitioning, Query Optimization
</details>

---

### Câu Hỏi 6
Một công ty cần xử lý dữ liệu streaming theo thời gian thực bằng các câu truy vấn SQL và gửi cảnh báo khi một số ngưỡng nghiệp vụ bị vượt quá. Dịch vụ nào nên được sử dụng?

A. Amazon Athena  
B. Amazon Kinesis Data Analytics  
C. Amazon Kinesis Data Firehose  
D. AWS Glue  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Kinesis Data Analytics (hiện nay là Managed Service for Apache Flink) cho phép xử lý và phân tích luồng dữ liệu streaming theo thời gian thực bằng SQL hoặc Apache Flink.
- Thực hiện phân tích trên luồng dữ liệu liên tục (streaming data).
- Có thể chuyển tiếp kết quả đến Lambda hoặc SNS để kích hoạt cảnh báo tức thời.
- Athena chỉ truy vấn dữ liệu tĩnh lưu trên S3.
- Firehose chỉ đảm nhận nạp dữ liệu, không phân tích tính toán.
- Glue dùng cho các batch job ETL.

**Tài liệu tham khảo:** Kinesis Data Analytics, Stream Processing
</details>

---

### Câu Hỏi 7
Một nhóm kỹ thuật dữ liệu cần chạy các công việc Apache Spark để xử lý các tập dữ liệu cực lớn. Họ muốn có một dịch vụ được quản lý (managed service) giúp tự động cấp phát và điều phối hạ tầng. Dịch vụ nào họ nên sử dụng?

A. Amazon Athena  
B. Amazon EMR  
C. AWS Glue  
D. Amazon Kinesis  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- EMR (Elastic MapReduce) là nền tảng xử lý dữ liệu lớn (big data) được quản lý hàng đầu của AWS.
- Hỗ trợ toàn diện Apache Spark, Hadoop, Presto, Hive,...
- Tự động cấp phát, cấu hình và mở rộng quy mô cụm EC2 (hoặc EMR Serverless).
- Tối ưu hóa sâu cho việc xử lý dữ liệu lớn ở quy mô petabyte.
- Athena dành cho truy vấn SQL serverless, không dùng để chạy cụm Spark tùy ý.
- Glue hỗ trợ Spark serverless dạng ETL job nhưng EMR cung cấp toàn quyền kiểm soát môi trường, cấu hình cụm và các thư viện chuyên sâu.
- Kinesis là dịch vụ streaming, không phải nền tảng xử lý dữ liệu hàng loạt/phân tán.

**Tài liệu tham khảo:** Amazon EMR, Big Data Processing
</details>

---

### Câu Hỏi 8
Một công ty có dữ liệu truyền phát trong Kinesis Data Streams và muốn nạp dữ liệu đó vào Amazon Redshift để phân tích. Giải pháp nào mang lại HIỆU QUẢ VẬN HÀNH CAO NHẤT?

A. Sử dụng Lambda để đọc từ Kinesis và ghi vào Redshift  
B. Sử dụng Kinesis Data Firehose để nạp dữ liệu vào Redshift  
C. Sử dụng các phiên bản EC2 chạy script tùy chỉnh  
D. Sử dụng EMR để xử lý và nạp dữ liệu  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Firehose có thể kết nối trực tiếp với nguồn Kinesis Data Streams và nạp tự động vào kho Redshift.
- Hoàn toàn managed, không cần viết code hay cấu hình consumer.
- Tự động mở rộng quy mô theo lưu lượng.
- Cơ chế nạp trung gian qua S3 và tự động chạy lệnh COPY tối ưu vào Redshift.
- Lambda đòi hỏi phải viết code quản lý batch, xử lý lỗi và kết nối DB.
- EC2 và EMR làm tăng đáng kể chi phí và gánh nặng bảo trì hạ tầng.

**Tài liệu tham khảo:** Kinesis Data Firehose, Redshift Integration
</details>

---

### Câu Hỏi 9
Một tổ chức sử dụng AWS Glue Crawlers để tự động nhận diện lược đồ (schema discovery) cho dữ liệu trên S3. Crawler cần được kích hoạt tự động mỗi khi có dữ liệu mới được đẩy lên. Điều này có thể được cấu hình như thế nào?

A. Chạy crawler thủ công hàng ngày  
B. Sử dụng Amazon EventBridge để kích hoạt crawler khi có sự kiện S3 PutObject  
C. Sử dụng AWS Config để phát hiện thay đổi  
D. Crawler không thể kích hoạt tự động  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Amazon EventBridge có thể lắng nghe các sự kiện tạo đối tượng S3 (như PutObject).
- Sự kiện S3 phát ra có thể dùng làm trigger gọi Glue Crawler chạy tự động.
- Giúp cập nhật schema vào Data Catalog ngay lập tức khi phát sinh dữ liệu mới.
- Chạy thủ công không mang tính tự động hóa theo thời gian thực.
- AWS Config theo dõi cấu hình tài nguyên AWS, không dùng để điều phối luồng dữ liệu ứng dụng.

**Tài liệu tham khảo:** AWS Glue, EventBridge Integration
</details>

---

### Câu Hỏi 10
Một Kinesis Data Stream đang có 4 shard. Các producer hiện đang đẩy vào 5.000 bản ghi mỗi giây. Vấn đề có khả năng xảy ra là gì và giải pháp tương ứng?

A. Các shard đang bị quá tải công suất; cần bổ sung thêm shard  
B. Thời gian lưu trữ (retention period) quá ngắn; cần tăng thêm  
C. Không có vấn đề gì, mức này vẫn nằm trong giới hạn  
D. Chuyển sang sử dụng Kinesis Data Firehose  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- Mỗi shard tiêu chuẩn hỗ trợ tối đa 1.000 bản ghi/giây (hoặc 1 MB/giây) cho việc ghi (write capacity).
- 4 shard = công suất tối đa 4.000 bản ghi/giây.
- 5.000 bản ghi/giây vượt quá công suất hiện tại.
- Ứng dụng sẽ gặp lỗi `ProvisionedThroughputExceededException`.
- Cần ít nhất 5 shard (hoặc chuyển luồng sang chế độ On-demand) để đáp ứng.
- Thời gian lưu trữ không ảnh hưởng đến băng thông ghi.

**Công thức tính:** 4 shard × 1.000 records/s = 4.000 records/s < 5.000 records/s cần thiết.

**Tài liệu tham khảo:** Kinesis Data Streams, Shard Capacity
</details>

---

### Câu Hỏi 11
Một công ty muốn trực quan hóa dữ liệu từ nhiều nguồn khác nhau bao gồm S3, RDS và Redshift. Họ cần xây dựng các biểu đồ, dashboard tương tác cho người dùng doanh nghiệp. Dịch vụ AWS nào nên được sử dụng?

A. Amazon Athena  
B. Amazon QuickSight  
C. Amazon CloudWatch  
D. Amazon Kinesis Data Analytics  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Amazon QuickSight là dịch vụ Business Intelligence (BI) và trực quan hóa dữ liệu trên nền tảng đám mây.
- Hỗ trợ kết nối liền mạch với nhiều nguồn dữ liệu (S3, RDS, Redshift, Aurora, On-premises,...).
- Tạo báo cáo và dashboard tương tác, phân quyền người dùng linh hoạt.
- Sử dụng engine SPICE trong bộ nhớ giúp tăng tốc độ phản hồi phân tích dữ liệu.
- Athena chỉ là công cụ truy vấn SQL thô.
- CloudWatch phục vụ giám sát hệ thống hạ tầng và log vận hành.
- Kinesis Data Analytics chuyên phân tích luồng streaming.

**Tài liệu tham khảo:** Amazon QuickSight, Business Intelligence
</details>

---

### Câu Hỏi 12
Một kiến trúc sư giải pháp cần đảm bảo dữ liệu trong Kinesis Data Streams được lưu giữ trong vòng 7 ngày để phục vụ việc xử lý lại dữ liệu khi cần. Cần cấu hình như thế nào?

A. Đặt thời gian lưu trữ (retention period) thành 168 giờ (7 ngày)  
B. Sử dụng Kinesis Data Firehose với bộ đệm (buffer) 7 ngày  
C. Bật chế độ lưu giữ dữ liệu mở rộng trong S3  
D. Kinesis không hỗ trợ lưu giữ dữ liệu quá 24 giờ  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- Kinesis Data Streams hỗ trợ lưu trữ dữ liệu từ 24 giờ (mặc định) lên tới tối đa 365 ngày (1 năm).
- 7 ngày tương ứng với 168 giờ cấu hình trong stream retention.
- Việc lưu giữ mở rộng quá 24 giờ sẽ phát sinh thêm chi phí tương ứng.
- Bộ đệm của Firehose tối đa chỉ 900 giây (15 phút), không thể đệm tới 7 ngày.
- S3 là đích lưu trữ ngoài, không phải cấu hình retention trực tiếp trên luồng Kinesis.

**Tài liệu tham khảo:** Kinesis Data Streams, Data Retention
</details>

---

### Câu Hỏi 13
Một pipeline ETL cần trích xuất và biến đổi dữ liệu từ nhiều nguồn, biên mục siêu dữ liệu (catalog metadata) và chạy các công việc theo lịch trình định kỳ. Dịch vụ AWS nào cung cấp đầy đủ các chức năng này?

A. Amazon EMR  
B. AWS Glue  
C. AWS Data Pipeline  
D. Amazon Athena  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- AWS Glue là dịch vụ tích hợp dữ liệu và ETL serverless hoàn chỉnh.
- Glue Data Catalog đóng vai trò làm kho lưu trữ metadata trung tâm.
- Glue Crawlers tự động phát hiện schema và cập nhật Catalog.
- Glue ETL Jobs thực hiện trích xuất, biến đổi và nạp dữ liệu (hỗ trợ Python/Spark).
- Tích hợp sẵn cơ chế lập lịch (schedule) và kích hoạt theo sự kiện.
- EMR đòi hỏi quản lý cụm máy chủ nhiều hơn.
- Data Pipeline là dịch vụ cũ và ít được mở rộng tính năng mới.
- Athena dùng để truy vấn SQL, không phải công cụ điều phối ETL.

**Tài liệu tham khảo:** AWS Glue, ETL Pipeline
</details>

---

### Câu Hỏi 14
Một công ty thu thập log ứng dụng trong CloudWatch Logs và muốn phân tích chúng bằng các câu lệnh SQL. Giải pháp nào mang lại HIỆU QUẢ CHI PHÍ CAO NHẤT cho việc lưu trữ và phân tích dài hạn?

A. Giữ nguyên toàn bộ log trong CloudWatch và dùng CloudWatch Logs Insights  
B. Xuất (export) log sang S3 và dùng Amazon Athena để truy vấn  
C. Stream log sang Kinesis và dùng Kinesis Data Analytics  
D. Nạp toàn bộ log vào Amazon Redshift  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Chi phí lưu trữ lâu dài của CloudWatch Logs đắt hơn đáng kể so với S3.
- Xuất log sang S3 giúp giảm thiểu tối đa chi phí lưu trữ dài hạn.
- Amazon Athena cho phép truy vấn trực tiếp trên dữ liệu log S3 bằng SQL chuẩn với mức phí rất rẻ ($5/TB quét).
- Giải pháp này tối ưu chi phí nhất khi tần suất phân tích log cũ không diễn ra liên tục từng phút.
- Giữ hàng terabyte log lâu năm trên CloudWatch Logs rất tốn kém.
- Kinesis và Redshift liên tục tiêu tốn chi phí duy trì hạ tầng.

**Tài liệu tham khảo:** CloudWatch Logs Export, Athena Cost Optimization
</details>

---

### Câu Hỏi 15
Một luồng phân phối Kinesis Data Firehose cần chuyển đổi cấu trúc dữ liệu JSON đầu vào bằng một hàm AWS Lambda trước khi lưu vào S3. Cần cấu hình điều này như thế nào?

A. Firehose không hỗ trợ chuyển đổi dữ liệu  
B. Bật tính năng chuyển đổi dữ liệu (data transformation) và chỉ định ARN của hàm Lambda  
C. Bắt buộc phải sử dụng Kinesis Data Analytics để chuyển đổi  
D. Phải chuyển đổi dữ liệu trước khi gửi vào Firehose  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Kinesis Data Firehose có tính năng tích hợp sẵn cho phép gọi AWS Lambda để chuyển đổi dữ liệu (Data Transformation).
- Chỉ cần bật tính năng trong cấu hình luồng và chọn hàm Lambda phù hợp.
- Firehose tự động gom đợt bản ghi và gọi Lambda để biến đổi, thêm/bớt trường hoặc định dạng lại dữ liệu trước khi gửi tới đích.
- Đây là tính năng native của Firehose mà không cần thêm dịch vụ streaming phụ trợ khác.

**Tài liệu tham khảo:** Kinesis Data Firehose, Data Transformation
</details>

---

### Câu Hỏi 16
Một ứng dụng phân tích truy vấn dữ liệu trên S3 bằng Athena. Các câu truy vấn chạy khá chậm dù dữ liệu đã được định dạng Parquet và phân vùng cẩn thận. Yếu tố nào sau đây có thể tiếp tục cải thiện hiệu năng?

A. Tối ưu kích thước tệp tin đạt khoảng 128 MB đến 1 GB cho mỗi tệp  
B. Chuyển đổi ngược dữ liệu về định dạng CSV  
C. Tắt tính năng phân vùng  
D. Chia dữ liệu thành nhiều tệp tin rất nhỏ (1 - 10 MB)  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- Vấn đề "quá nhiều tệp nhỏ" (small files problem) gây nghẽn hiệu năng nghiêm trọng cho Athena do overhead mở tệp, đọc metadata S3 và phân bổ worker.
- Kích thước tệp lý tưởng cho Athena và các hệ thống phân tán là từ 128 MB đến 1 GB.
- Gộp các tệp nhỏ thành tệp kích thước tối ưu giúp Athena quét dữ liệu nhanh hơn và giảm chi phí overhead.
- CSV kém hiệu quả hơn rất nhiều so với Parquet.
- Nhiều tệp nhỏ từ 1-10 MB sẽ làm truy vấn chậm đi đáng kể.

**Tài liệu tham khảo:** Athena Performance, File Size Optimization
</details>

---

### Câu Hỏi 17
Một công ty sử dụng Athena kết hợp với AWS Glue Data Catalog. Họ muốn đảm bảo các nhóm dự án khác nhau chỉ có thể truy vấn các tập dữ liệu thuộc quyền quản lý của nhóm mình. Quyền truy cập nên được kiểm soát như thế nào?

A. Sử dụng S3 Bucket Policies  
B. Sử dụng các chính sách IAM kết hợp quyền truy cập Glue Catalog  
C. Tạo riêng từng tài khoản AWS riêng biệt cho mỗi nhóm  
D. Chỉ sử dụng Athena Workgroups  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Các chính sách IAM cho phép phân quyền chi tiết (fine-grained access control) tới các database và bảng cụ thể trong AWS Glue Data Catalog.
- Khi người dùng chạy Athena, Athena sẽ dùng quyền IAM của họ để kiểm tra quyền truy cập vào bảng/cột trong Glue Data Catalog.
- Có thể kết hợp cùng chính sách S3 để đảm bảo quyền truy cập file vật lý.
- Tạo nhiều tài khoản AWS riêng chỉ vì phân quyền database là quá phức tạp và khó quản trị.
- Athena Workgroups phân tách lịch sử truy vấn và kiểm soát chi phí, không thay thế được việc phân quyền bảng/cột dữ liệu.

**Tài liệu tham khảo:** Athena Security, Glue Catalog Permissions
</details>

---

### Câu Hỏi 18
Một ứng dụng thời gian thực cần đảm bảo thứ tự của các sự kiện (event ordering) cho từng người dùng riêng lẻ. Các sự kiện phát sinh từ cùng một người dùng phải được xử lý đúng theo thứ tự xuất hiện. Tính năng nào của Kinesis đảm bảo điều này?

A. Dùng chung một shard duy nhất cho tất cả bản ghi  
B. Sử dụng User ID làm Khóa phân vùng (Partition Key)  
C. Bật tính năng Kinesis Enhanced Fan-out  
D. Dùng nhiều shard và phân phối dữ liệu theo thuật toán Round-robin  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Khóa phân vùng (Partition Key) quyết định bản ghi sẽ được định tuyến vào shard nào (dựa trên hàm hash MD5).
- Các bản ghi có cùng Partition Key (ở đây là User ID) luôn luôn được đưa vào cùng một shard.
- Bên trong một shard, Kinesis đảm bảo thứ tự bản ghi tuyệt đối theo số thứ tự (sequence number).
- Dùng một shard duy nhất sẽ không thể mở rộng quy mô tải (scalability).
- Phân phối Round-robin sẽ khiến sự kiện của cùng một người dùng bị rải rác sang nhiều shard, phá vỡ tính đảm bảo về thứ tự.

**Tài liệu tham khảo:** Kinesis Data Streams, Ordering Guarantees
</details>

---

### Câu Hỏi 19
Một công ty cần nạp VPC Flow Logs vào Amazon S3 để phân tích bằng Athena. Giải pháp cần được quản lý hoàn toàn tự động với cấu hình thiết lập tối thiểu. Cần lựa chọn phương án nào?

A. Sử dụng Kinesis Data Streams kết hợp Lambda  
B. Cấu hình Kinesis Data Firehose làm đích đến của VPC Flow Logs  
C. Xuất log thủ công từ CloudWatch Logs  
D. Dựng các máy chủ EC2 tùy chỉnh để thu thập log  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- VPC Flow Logs hỗ trợ đẩy log trực tiếp tới Kinesis Data Firehose (ngoài S3 và CloudWatch Logs).
- Firehose tự động chuyển giao và nạp log vào S3 với khả năng nén và định dạng theo phân vùng thời gian.
- Hoàn toàn serverless, không cần viết code xử lý hay thiết lập máy chủ.
- Xuất log thủ công không đáp ứng tính tự động.
- Dùng Kinesis Data Streams hoặc EC2 đòi hỏi phải cấu hình và vận hành hạ tầng phức tạp.

**Tài liệu tham khảo:** VPC Flow Logs, Kinesis Data Firehose
</details>

---

### Câu Hỏi 20
Một Athena Workgroup được cấu hình hạn mức sử dụng dữ liệu (data usage control) là 1 TB mỗi ngày. Một truy vấn của người dùng dự kiến sẽ phải quét 1.5 TB dữ liệu. Điều gì sẽ xảy ra?

A. Truy vấn vẫn chạy bình thường và quét 1.5 TB dữ liệu  
B. Truy vấn bị từ chối và hủy bỏ (rejected)  
C. Truy vấn vẫn chạy nhưng chỉ quét tối đa 1 TB dữ liệu  
D. Người dùng nhận được cảnh báo nhưng truy vấn vẫn tiếp tục thực thi  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: B**

**Giải thích:**
- Athena Workgroup cung cấp tính năng Data Usage Limit để bảo vệ và kiểm soát chi phí.
- Khi một truy vấn vượt quá giới hạn đã đặt ra cho nhóm làm việc, truy vấn đó sẽ bị từ chối (hard limit).
- Cơ chế này ngăn chặn việc phát sinh chi phí đột biến ngoài ý muốn.
- Truy vấn không chạy dở dang hay thực thi một phần.
- Người dùng cần tối ưu hóa câu truy vấn (lọc phân vùng, chọn cột cụ thể) hoặc yêu cầu quản trị viên nâng hạn mức.

**Tài liệu tham khảo:** Athena Workgroups, Cost Controls
</details>

---

### Câu Hỏi 21
Một công ty dịch vụ tài chính cần chia sẻ an toàn các tập dữ liệu tài chính của bên thứ ba đã qua chọn lọc cho các chuyên viên phân tích trên AWS. Giải pháp phải hỗ trợ cấp quyền theo dạng thuê bao (subscription) và tự động cập nhật khi có dữ liệu mới. Dịch vụ AWS nào nên được sử dụng?

A. AWS Data Exchange  
B. Amazon S3  
C. AWS Glue Data Catalog  
D. Amazon Redshift Data Sharing  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- AWS Data Exchange giúp việc tìm kiếm, đăng ký thuê bao và sử dụng dữ liệu của bên thứ ba trên AWS trở nên dễ dàng, bảo mật.
- Tự động hóa quá trình nhận bản cập nhật tập dữ liệu mới thông qua thông báo và tích hợp sẵn với S3, Redshift hay Lake Formation.
- Amazon S3 chỉ là dịch vụ lưu trữ thuần túy, không có tính năng thương mại hóa thuê bao hay marketplace.
- Glue Data Catalog chỉ quản lý metadata.
- Redshift Data Sharing dùng để chia sẻ trực tiếp dữ liệu giữa các cụm Redshift nội bộ.

**Tài liệu tham khảo:** AWS Data Exchange, Data Sharing
</details>

---

### Câu Hỏi 22
Một công ty y tế muốn xây dựng một Data Lake an toàn trên AWS để lưu trữ và phân tích dữ liệu bệnh nhân nhạy cảm. Họ cần kiểm soát truy cập chi tiết tới từng hàng/cột, biên mục dữ liệu tập trung và tích hợp dễ dàng với các dịch vụ phân tích. Dịch vụ nào nên được dùng để quản lý phân quyền và dữ liệu?

A. AWS Lake Formation  
B. Amazon S3  
C. AWS Glue  
D. Amazon Athena  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- AWS Lake Formation đơn giản hóa việc thiết lập, bảo mật và quản lý Data Lake.
- Cung cấp cơ chế phân quyền kiểm soát truy cập rất chi tiết ở cấp độ bảng, cột và thậm chí từng hàng (row-level / column-level security).
- Tích hợp chặt chẽ với Glue Data Catalog và các công cụ phân tích dữ liệu như Athena, Redshift, EMR.
- S3 lưu trữ dữ liệu nhưng không hỗ trợ phân quyền ở mức cột/hàng của bảng logic.
- Glue đảm nhận ETL và lưu schema cơ bản, nhưng Lake Formation mở rộng thêm lớp quản trị bảo mật phân quyền tập trung.

**Tài liệu tham khảo:** AWS Lake Formation, Data Lake Security
</details>

---

### Câu Hỏi 23
Một công ty truyền thông cần tìm kiếm, trực quan hóa và phân tích khối lượng lớn dữ liệu log và sự kiện gần như theo thời gian thực (near real-time). Dịch vụ AWS nào là phù hợp nhất cho trường hợp này?

A. Amazon OpenSearch Service  
B. Amazon Athena  
C. Amazon Redshift  
D. AWS Glue  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- Amazon OpenSearch Service (tiền thân là Elasticsearch Service) được tối ưu chuyên biệt cho việc lập chỉ mục tìm kiếm văn bản đầy đủ (full-text search), phân tích log ứng dụng và trực quan hóa thời gian thực qua OpenSearch Dashboards (hoặc Kibana).
- Hỗ trợ đánh chỉ mục và truy vấn dữ liệu theo thời gian thực với độ trễ thấp.
- Athena dành cho truy vấn SQL dạng ad-hoc trên dữ liệu tĩnh S3.
- Redshift là kho dữ liệu OLAP phức tạp, không tối ưu cho tìm kiếm chuỗi log tự do thời gian thực.
- Glue là công cụ xử lý ETL.

**Tài liệu tham khảo:** Amazon OpenSearch Service, Log Analytics
</details>

---

### Câu Hỏi 24
Một nhóm kỹ thuật dữ liệu cần tiếp nhận luồng dữ liệu truyền phát từ Apache Kafka vào AWS để phân tích và lưu trữ. Dịch vụ AWS nào cung cấp môi trường Kafka được quản lý hoàn toàn (fully managed) và có tính sẵn sàng cao?

A. Amazon MSK  
B. Amazon Kinesis Data Streams  
C. Amazon SQS  
D. AWS Glue Streaming  

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: A**

**Giải thích:**
- Amazon MSK (Amazon Managed Streaming for Apache Kafka) cung cấp dịch vụ Apache Kafka được AWS quản lý toàn diện.
- Tương thích 100% với các ứng dụng, producer/consumer và hệ sinh thái công cụ Apache Kafka sẵn có mà không cần sửa code.
- AWS tự động lo việc cấp phát, cập nhật bản vá, giám sát và đảm bảo tính sẵn sàng cao đa AZ.
- Kinesis Data Streams là dịch vụ proprietary của AWS, không tương thích API của Apache Kafka.
- SQS là hàng đợi thông điệp, không phải cụm Kafka.
- Glue Streaming là công việc ETL streaming, không phải cụm Kafka.

**Tài liệu tham khảo:** Amazon MSK, Streaming Data
</details>

---

## Tóm Tắt Ôn Tập

### Các Khái Niệm Cốt Lõi Đã Kiểm Tra:
1. **Amazon Athena**: Truy vấn SQL serverless trực tiếp trên S3, tối ưu chi phí bằng phân vùng và Parquet.
2. **Kinesis Data Streams**: Truyền phát dữ liệu thời gian thực, quản lý shard, đảm bảo thứ tự qua Partition Key.
3. **Kinesis Data Firehose**: Tự động gom nạp dữ liệu vào S3/Redshift/OpenSearch, hỗ trợ biến đổi qua Lambda.
4. **Kinesis Data Analytics**: Phân tích luồng dữ liệu streaming thời gian thực bằng SQL/Flink.
5. **Amazon EMR**: Cụm xử lý dữ liệu lớn được quản lý, chuyên chạy Apache Spark, Hadoop, Hive.
6. **AWS Glue**: Dịch vụ ETL serverless, Glue Data Catalog, Crawlers tự động tìm kiếm schema.
7. **Amazon QuickSight**: Nền tảng Business Intelligence, tạo dashboard tương tác trực quan với bộ nhớ SPICE.
8. **AWS Data Exchange**: Chia sẻ và đăng ký sử dụng dữ liệu của bên thứ ba an toàn.
9. **AWS Lake Formation**: Bảo mật Data Lake tập trung, phân quyền chi tiết tới cấp cột/hàng.
10. **Amazon OpenSearch Service**: Tìm kiếm văn bản, phân tích và trực quan hóa log thời gian thực.
11. **Amazon MSK**: Dịch vụ Apache Kafka được AWS quản trị hoàn toàn.

### Mẹo Thi Cần Nhớ:
- ✅ Athena tính phí $5 trên mỗi TB dữ liệu quét - tối ưu bằng định dạng Parquet và phân vùng (partition).
- ✅ Mỗi Kinesis shard: ghi 1 MB/giây hoặc 1.000 bản ghi/giây; đọc 2 MB/giây.
- ✅ Sử dụng Firehose khi cần nạp dữ liệu tự động vào S3/Redshift/OpenSearch mà không cần custom consumer.
- ✅ Sử dụng Data Streams khi cần tự viết logic xử lý dữ liệu với độ trễ thấp và đảm bảo thứ tự bản ghi.
- ✅ Partition Key quyết định Shard (cùng Partition Key = cùng Shard = đảm bảo thứ tự xử lý).
- ✅ Glue Crawlers tự động quét dữ liệu trên S3/RDS để lập sơ đồ schema lưu vào Glue Data Catalog.
- ✅ EMR lý tưởng cho khối lượng công việc xử lý lớn cần tùy biến sâu với Apache Spark/Hadoop.
- ✅ QuickSight phù hợp để dựng dashboard báo cáo BI đa nguồn dữ liệu.
- ✅ Định dạng Parquet/ORC dạng cột giúp giảm chi phí quét của Athena từ 30% đến 90% so với CSV/JSON.
