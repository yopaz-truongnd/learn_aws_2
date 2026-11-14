# 04: Storage Services - Tóm Tắt Siêu Tốc (Ultra Fast Learning) 🚀

## Các hạng lưu trữ của Amazon S3 (S3 Storage Classes)
| Hạng lưu trữ | Trường hợp sử dụng tối ưu | Thời gian lấy dữ liệu (Retrieval) | Lưu trữ tối thiểu | Tính sẵn sàng |
|---|---|---|---|:---:|
| **S3 Standard** | Dữ liệu truy cập thường xuyên | Ngay lập tức (mili-giây) | Không quy định | 99.99% |
| **S3 Intelligent-Tiering** | Mô hình truy cập không xác định hoặc biến động | Ngay lập tức (Tự động chuyển hạng) | Không quy định | 99.9% |
| **S3 Standard-IA** | Dữ liệu ít truy cập nhưng cần lấy ngay | Ngay lập tức (mili-giây) | 30 ngày | 99.9% |
| **S3 One Zone-IA** | Dữ liệu không trọng yếu, có thể tái tạo (1 AZ) | Ngay lập tức (mili-giây) | 30 ngày | 99.5% |
| **S3 Glacier Instant Retrieval** | Lưu trữ dài hạn nhưng cần truy xuất tức thì | Ngay lập tức (mili-giây) | 90 ngày | 99.9% |
| **S3 Glacier Flexible Retrieval** | Sao lưu lưu trữ thông thường (Archive) | 1–5 phút (Expedited) đến 12 giờ | 90 ngày | 99.99% |
| **S3 Glacier Deep Archive** | Lưu trữ lâu năm (Tuân thủ pháp lý, 7–10 năm) | 12 đến 48 giờ (Chi phí rẻ nhất AWS) | 180 ngày | 99.99% |

**Mẹo ghi nhớ: S-I-S-O-G³** (Standard, Intelligent, Standard-IA, One Zone, 3 loại Glacier).  
**Độ bền bỉ (Durability)**: Toàn bộ các hạng S3 đều đạt **11 số 9 (99.999999999%)**.

## Các tính năng S3 then chốt trong đề thi

### Quản lý phiên bản (S3 Versioning)
- Lưu giữ nhiều phiên bản lịch sử của cùng một đối tượng (file).
- Bảo vệ dữ liệu trước việc vô tình bị ghi đè hoặc bị xóa nhầm.
- **Quy tắc thi**: Một khi đã Bật Versioning thì **chỉ có thể Tạm dừng (Suspend)**, không thể Tắt (Disable) hoàn toàn.
- Khi người dùng xóa file, S3 chỉ tạo một `Delete Marker`. Muốn khôi phục chỉ cần xóa Delete Marker đi.

### Mã hóa dữ liệu (S3 Encryption)
- **SSE-S3**: Khóa mã hóa do AWS tự động tạo và quản lý (chuẩn AES-256).
- **SSE-KMS**: Sử dụng khóa của AWS Key Management Service (hỗ trợ kiểm toán vết truy cập qua CloudTrail và phân quyền chi tiết).
- **SSE-C**: Khách hàng tự cung cấp và quản lý khóa bí mật riêng khi upload.
- **Client-Side Encryption**: Khách hàng tự mã hóa file trước khi gửi qua Internet lên AWS.

### Sao chép dữ liệu (S3 Replication)
- **CRR (Cross-Region Replication)**: Sao chép sang Region khác (tuân thủ luật pháp, giảm độ trễ cho người dùng toàn cầu).
- **SRR (Same-Region Replication)**: Sao chép sang bucket khác trong cùng Region (tập trung log, đồng bộ môi trường Test/Prod).
- **Điều kiện bắt buộc**: **Cả bucket nguồn và bucket đích đều phải BẬT Versioning**.

### Chính sách vòng đời (S3 Lifecycle Rules)
- **Transition Actions**: Tự động chuyển dữ liệu sang các hạng rẻ hơn theo thời gian (Ví dụ: sau 30 ngày chuyển sang Standard-IA, sau 90 ngày chuyển sang Glacier Deep Archive).
- **Expiration Actions**: Tự động xóa vĩnh viễn các file cũ hoặc các phiên bản không còn sử dụng sau số ngày quy định.

### Tối ưu hiệu năng S3 (Performance)
- **Giới hạn Request**: **3.500 PUT/COPY/POST/DELETE** và **5.500 GET/HEAD** mỗi giây trên mỗi thư mục con (prefix).
- **Multipart Upload**: **Bắt buộc** đối với các file dung lượng trên 5 GB; **khuyến nghị** sử dụng cho các file trên 100 MB để tải song song và tăng tốc độ.
- **S3 Transfer Acceleration**: Tận dụng mạng lưới Edge Locations của CloudFront để tăng tốc độ tải file từ khắp nơi trên thế giới vào S3.
- **Byte-Range Fetches**: Tải song song từng phần (bytes) của một file lớn hoặc chỉ tải phần tiêu đề cần đọc.

---

## Ổ đĩa khối Amazon EBS (Elastic Block Store)

### Các loại ổ đĩa EBS
| Loại Volume | IOPS tối đa | Băng thông (Throughput) | Trường hợp sử dụng chuẩn trong đề thi |
|---|---|---|---|
| **gp3** (SSD thế hệ mới) | 16.000 IOPS | 1.000 MB/s | Đa dụng, tối ưu chi phí (cấu hình độc lập IOPS và dung lượng) |
| **gp2** (SSD thế hệ cũ) | 16.000 IOPS | 250 MB/s | Đa dụng (IOPS tự tăng theo dung lượng ổ đĩa) |
| **io2 / io1** (SSD Provisioned) | Lên tới 256.000 IOPS | 4.000 MB/s | Database hiệu năng cực cao, độ trễ thấp dưới 1ms |
| **st1** (HDD Throughput) | 500 IOPS | 500 MB/s | Dữ liệu lớn (Big Data), Data Warehousing, file log tuần tự lớn |
| **sc1** (HDD Cold) | 250 IOPS | 250 MB/s | Dữ liệu nguội, ít truy cập, chi phí rẻ nhất họ ổ đĩa |

- **SSD (gp, io)**: Tối ưu cho truy xuất ngẫu nhiên dung lượng nhỏ (Random I/O), Database OLTP, ổ cài OS (Boot Volume).
- **HDD (st, sc)**: Tối ưu cho truy xuất tuần tự dung lượng lớn (Sequential I/O), **KHÔNG THỂ làm ổ khởi động OS (Boot Volume)**.

### Đặc điểm cốt lõi của EBS
- **Khóa theo AZ (AZ-locked)**: Ổ EBS tạo ở AZ nào thì chỉ có thể gắn vào máy ảo EC2 nằm trong đúng AZ đó.
- **EBS Snapshots**: Sao lưu ảnh chụp ổ đĩa được lưu trữ an toàn trên Amazon S3 (sao lưu dạng gia tăng - Incremental), có thể copy sang Region khác.
- **Multi-Attach**: Chỉ hỗ trợ trên dòng **io1/io2**, cho phép gắn 1 ổ đĩa đồng thời vào tối đa 16 máy ảo EC2 trong cùng 1 AZ (dùng cho cụm clustered database).

---

## Hệ thống tệp mạng Amazon EFS (Elastic File System)
- Giao thức tệp mạng chuẩn **NFS v4.1**.
- **Hỗ trợ Multi-AZ**: Cho phép hàng trăm máy ảo EC2 tại nhiều AZ khác nhau gắn (mount) đọc/ghi đồng thời.
- **Chỉ tương thích với hệ điều hành Linux** (Không hỗ trợ máy ảo Windows).
- Tự động co giãn dung lượng (Pay-per-use), không cần cấp phát trước kích thước ổ.

---

## Dịch vụ lưu trữ chuyên biệt khác

### Amazon FSx (Hệ thống tệp hiệu năng cao)
- **FSx for Windows File Server**: Hỗ trợ giao thức SMB, tích hợp sẵn Microsoft Active Directory, NTFS (dành riêng cho Windows).
- **FSx for Lustre**: Tối ưu cho tính toán khoa học hiệu năng cao (HPC), Machine Learning, tốc độ hàng trăm GB/s.
- **FSx for NetApp ONTAP**: Hỗ trợ đa giao thức (NFS, SMB, iSCSI), chống trùng lặp dữ liệu (deduplication).

### AWS Storage Gateway (Cầu nối lưu trữ Hybrid Cloud)
- **File Gateway**: Cho phép máy chủ On-premises lưu trữ trực tiếp file vào S3 thông qua giao thức mạng quen thuộc NFS/SMB.
- **Volume Gateway**: Cung cấp ổ đĩa mạng ảo iSCSI (Cached volume hoặc Stored volume) cho hệ thống tại chỗ.
- **Tape Gateway**: Thay thế hệ thống băng từ vật lý truyền thống bằng băng từ ảo lưu trên S3/Glacier.

### Họ thiết bị phần cứng AWS Snow Family (Chuyển dữ liệu ngoại tuyến)
- **AWS Snowcone**: Thiết bị nhỏ gọn 8 TB (nặng 2.1 kg), tích hợp tính năng tính toán biên.
- **AWS Snowball Edge**: Vali chống va đập 80 TB dung lượng, có CPU/GPU để xử lý dữ liệu trước khi chuyển về AWS.
- **AWS Snowmobile**: Xe container tải trọng lớn chở 100 PB dữ liệu (dành cho di dời toàn bộ trung tâm dữ liệu).
- **Khi nào chọn**: Khi cần chuyển hàng chục TB đến hàng trăm PB mà đường truyền Internet bị hạn chế hoặc quá chậm (mất nhiều tháng).
