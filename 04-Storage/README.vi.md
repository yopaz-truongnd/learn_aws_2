# Module 04: Dịch Vụ Lưu Trữ (Storage)

## 📚 Tổng Quan

Các dịch vụ lưu trữ của AWS cho kỳ thi SAA-C03: S3, EBS, EFS, Storage Gateway và Snow Family.

**Tỷ trọng trong đề thi**: khoảng 15-20%

---

## 🎯 Dịch Vụ Chính

1. **Amazon S3** - lưu trữ đối tượng (object storage)
2. **Amazon EBS** - block storage cho EC2
3. **Amazon EFS** - lưu trữ file (NFS)
4. **AWS Storage Gateway** - lưu trữ hybrid cloud
5. **AWS Snow Family** - chuyển dữ liệu bằng thiết bị vật lý
6. **Amazon FSx** - hệ thống file do AWS quản lý

---

## 1. Amazon S3

### Tổng quan
- **Simple Storage Service** - lưu trữ đối tượng
- Dung lượng không giới hạn
- Mỗi object tối đa 5 TB
- Độ bền (durability) 11 số 9 (99.999999999%)
- Tên bucket là duy nhất trên toàn cầu

### Storage class

| Class | Trường hợp dùng | Durability | Availability | Lưu tối thiểu |
|-------|-----------------|------------|--------------|---------------|
| **Standard** | Truy cập thường xuyên | 11 số 9 | 99.99% | Không |
| **Intelligent-Tiering** | Tần suất không rõ/thay đổi | 11 số 9 | 99.9% | Không |
| **Standard-IA** | Ít truy cập | 11 số 9 | 99.9% | 30 ngày |
| **One Zone-IA** | Ít truy cập, không quan trọng | 11 số 9 | 99.5% | 30 ngày |
| **Glacier Instant** | Lưu trữ dài hạn, lấy ngay | 11 số 9 | 99.9% | 90 ngày |
| **Glacier Flexible** | Lưu trữ dài hạn, lấy sau vài phút đến vài giờ | 11 số 9 | 99.99% | 90 ngày |
| **Glacier Deep Archive** | Lưu trữ rất lâu dài | 11 số 9 | 99.99% | 180 ngày |

**Mẹo nhớ: "SIG-GIZ-OD"**
- Standard, Intelligent, Glacier (3 loại), One Zone, Deep Archive

### Tính năng của S3

**Versioning:**
- Giữ nhiều phiên bản của object
- Chống xoá nhầm
- Đã bật thì chỉ tạm dừng (suspend) được, không tắt hẳn được

**Lifecycle Policy:**
- Chuyển object giữa các storage class
- Cho object hết hạn sau một khoảng thời gian
- Ví dụ:
  - Chuyển sang IA sau 30 ngày
  - Chuyển sang Glacier sau 90 ngày
  - Xoá sau 365 ngày

**Replication (sao chép):**
- **CRR** (Cross-Region Replication): khác Region
- **SRR** (Same-Region Replication): cùng Region
- Bắt buộc bật versioning
- Trường hợp dùng: tuân thủ, giảm độ trễ, khôi phục thảm hoạ

**Mã hoá:**
- **SSE-S3**: khoá do AWS quản lý
- **SSE-KMS**: khoá quản lý trong AWS KMS
- **SSE-C**: khoá do khách hàng cung cấp
- **Client-Side**: mã hoá trước khi upload

**Kiểm soát truy cập:**
- Bucket policy (JSON)
- IAM policy
- ACL (cách cũ)
- Block Public Access (bật mặc định)

**S3 Transfer Acceleration:**
- Upload tới edge location → CloudFront → S3
- Truyền nhanh hơn ở khoảng cách xa
- Đi qua mạng backbone của AWS

**S3 Event Notification:**
- Kích hoạt Lambda, SQS, SNS
- Sự kiện: tạo, xoá, khôi phục object

### Hiệu năng S3

**Multipart Upload:**
- Bắt buộc với object > 5 GB
- Nên dùng với object > 100 MB
- Upload các phần song song

**S3 Select:**
- Lấy một phần dữ liệu bằng SQL
- Lọc ngay tại S3 (truyền ít dữ liệu hơn)
- Nhanh hơn tới 400%, rẻ hơn 80%

**Tốc độ request:**
- 3.500 PUT/COPY/POST/DELETE mỗi giây cho mỗi prefix
- 5.500 GET/HEAD mỗi giây cho mỗi prefix

---

## 2. Amazon EBS

### Tổng quan
**Elastic Block Store** - lưu trữ dạng block cho EC2

**Đặc điểm:**
- Gắn với một AZ (chỉ attach được vào EC2 cùng AZ)
- Tồn tại độc lập với EC2 instance
- Tự động nhân bản trong AZ
- Tháo ra và gắn lại được
- Dung lượng tối đa: 64 TB mỗi volume

### Loại EBS volume

| Loại | Tên | IOPS | Throughput | Trường hợp dùng |
|------|-----|------|------------|-----------------|
| **gp3** | General Purpose SSD | 3.000-16.000 | 125-1.000 MB/s | Boot volume, desktop ảo |
| **gp2** | General Purpose SSD | 3-16.000 | Theo dung lượng | Đa dụng đời cũ |
| **io2** | Provisioned IOPS SSD | 64.000 | 1.000 MB/s | Database, ứng dụng quan trọng |
| **io1** | Provisioned IOPS SSD | 64.000 | 1.000 MB/s | Provisioned IOPS đời cũ |
| **st1** | Throughput Optimized HDD | 500 | 500 MB/s | Big data, data warehouse |
| **sc1** | Cold HDD | 250 | 250 MB/s | Ít truy cập, rẻ nhất |

**Cách chọn:**
- **SSD (gp3/io2)**: workload giao dịch, boot volume
- **HDD (st1/sc1)**: cần throughput lớn, big data (không làm boot volume được)

### Tính năng của EBS

**Snapshot:**
- Sao lưu tăng dần (incremental) vào S3
- Snapshot đầu tiên = bản đầy đủ
- Các lần sau = chỉ phần thay đổi
- Copy được sang Region khác
- Tạo được AMI từ snapshot

**Mã hoá:**
- Mã hoá khi lưu trữ và khi truyền
- Dùng AWS KMS
- Ảnh hưởng hiệu năng rất nhỏ
- Muốn mã hoá volume đang có thì đi qua snapshot

**Multi-Attach (chỉ io1/io2):**
- Gắn cùng một volume vào nhiều EC2 instance
- Mọi instance phải cùng AZ
- Tối đa 16 instance
- Dùng cho: ứng dụng dạng cluster

---

## 3. Amazon EFS

### Tổng quan
**Elastic File System** - hệ thống file NFS do AWS quản lý

**Đặc điểm:**
- Multi-AZ, dịch vụ cấp Region
- Tự động mở rộng (tới petabyte)
- Giao thức NFSv4.1
- Chỉ dùng cho Linux
- Mount được vào hàng nghìn EC2 instance

### Performance mode của EFS

**1. General Purpose:**
- Độ trễ thấp
- Chế độ mặc định
- Dùng cho: web server, CMS

**2. Max I/O:**
- Độ trễ cao hơn
- Tổng throughput lớn hơn
- Dùng cho: big data, xử lý media

### Throughput mode của EFS

**1. Bursting:**
- Throughput tăng theo dung lượng file system
- Chế độ mặc định

**2. Provisioned:**
- Đặt throughput độc lập với dung lượng
- Trả tiền theo throughput đã đặt

**3. Elastic:**
- Tự động điều chỉnh throughput
- Dùng bao nhiêu trả bấy nhiêu

### Storage class của EFS

- **Standard**: truy cập thường xuyên
- **IA (Infrequent Access)**: tiết kiệm cho file không dùng hằng ngày
- **Lifecycle Management**: tự động chuyển file sang IA

---

## 4. AWS Storage Gateway

### Tổng quan
**Lưu trữ hybrid cloud** - cầu nối giữa on-premises và AWS

### Các loại

**1. File Gateway (NFS/SMB):**
- Lưu file thành object trong S3
- Cache cục bộ cho dữ liệu hay dùng
- Dùng cho: chia sẻ file, sao lưu

**2. Volume Gateway:**
- Volume dạng block storage
- Hai chế độ:
  - **Cached Volumes**: dữ liệu hay dùng được cache tại chỗ
  - **Stored Volumes**: toàn bộ dữ liệu ở tại chỗ, sao lưu bất đồng bộ lên S3
- Dùng cho: khôi phục thảm hoạ, sao lưu

**3. Tape Gateway:**
- Thư viện băng từ ảo (VTL)
- Thay thế hạ tầng băng từ vật lý
- Lưu băng trong Glacier
- Dùng cho: lưu trữ dài hạn, tuân thủ

---

## 5. AWS Snow Family

### Tổng quan
**Thiết bị vật lý** để di chuyển dữ liệu và xử lý tại biên (edge computing)

### Thiết bị

**1. Snowcone:**
- Thiết bị nhỏ nhất
- Dung lượng **8 TB** (HDD) hoặc **14 TB** (SSD)
- 4 GB RAM, 2 CPU
- Chạy được EC2 instance
- Gọn nhẹ, bền chắc
- Dùng cho: edge computing, nơi hẻo lánh

**2. Snowball Edge:**
- **Storage Optimized**: 80 TB lưu trữ
- **Compute Optimized**: 42 TB lưu trữ + nhiều compute hơn
- Chạy EC2, Lambda tại chỗ
- Ghép cluster nhiều thiết bị
- Dùng cho: di chuyển dữ liệu lớn, xử lý tại biên

**3. Snowmobile:**
- Dung lượng **100 PB**
- Container đặt trên xe tải
- Theo dõi GPS, có bảo vệ vũ trang
- Dùng cho: di chuyển cả data center, tập dữ liệu khổng lồ

### Khi nào dùng Snow

**Dùng Snow Family khi:**
- Băng thông hạn chế
- Chi phí mạng cao
- Truyền qua mạng mất > 1 tuần
- Cần chuyển dữ liệu offline
- Cần edge computing

**Công thức**: nếu truyền qua mạng mất > 1 tuần thì dùng Snow

---

## 6. Amazon FSx

### FSx for Windows File Server
- Hệ thống file Windows do AWS quản lý
- Giao thức **SMB**
- Tích hợp Active Directory
- Sao lưu được quản lý hoàn toàn
- Có SSD và HDD
- Dùng cho: ứng dụng Windows, thư mục home

### FSx for Lustre
- Hệ thống file hiệu năng cao
- **Tương thích POSIX**
- Độ trễ dưới mili giây
- Tích hợp với S3
- Throughput lên tới hàng trăm GB/s
- Dùng cho: HPC, machine learning, xử lý video

---

## 🎯 Bảng Quyết Định Lưu Trữ

```
Cần lưu trữ?
├─ Lưu file/backup dạng object? → S3
├─ Block storage cho EC2? → EBS
├─ Hệ thống file dùng chung (Linux)? → EFS
├─ Hệ thống file dùng chung (Windows)? → FSx for Windows
├─ Tính toán hiệu năng cao (HPC)? → FSx for Lustre
├─ Tích hợp hybrid cloud? → Storage Gateway
└─ Chuyển dữ liệu offline bằng thiết bị? → Snow Family
```

---

## 📊 So Sánh Lưu Trữ

| Tính năng | S3 | EBS | EFS | FSx Windows |
|-----------|----|----|-----|-------------|
| **Loại** | Object | Block | File (NFS) | File (SMB) |
| **Truy cập** | HTTP/API | Gắn vào EC2 | Mount (NFS) | Mount (SMB) |
| **Phạm vi** | Region | AZ | Region | Region/Multi-AZ |
| **Chia sẻ** | Qua URL/API | Một EC2* | Nhiều EC2 | Nhiều instance |
| **Dung lượng tối đa** | Không giới hạn | 64 TB/volume | Không giới hạn | 64 TB |
| **Trường hợp dùng** | File, backup | Ổ boot, DB | File dùng chung | Ứng dụng Windows |

*Trừ Multi-Attach của io1/io2 (tối đa 16 EC2)

---

## 🎯 Mẹo Thi

### Tình huống thường gặp

**Tình huống**: *Lưu hàng triệu ảnh do người dùng tải lên*
→ **S3 Standard** (dung lượng không giới hạn, truy cập qua HTTP)

**Tình huống**: *Hệ thống file dùng chung cho EC2 Linux ở nhiều AZ*
→ **Amazon EFS**

**Tình huống**: *Block storage bền vững cho database trên EC2*
→ **EBS (io2 nếu cần hiệu năng cao)**

**Tình huống**: *Lưu dữ liệu hiếm khi đọc, chi phí thấp nhất*
→ **S3 Glacier Deep Archive**

**Tình huống**: *Chuyển 50 TB từ on-premises lên AWS, băng thông hạn chế*
→ **AWS Snowball Edge**

**Tình huống**: *Chia sẻ file Windows có Active Directory*
→ **FSx for Windows File Server**

**Tình huống**: *Workload HPC cần độ trễ dưới mili giây*
→ **FSx for Lustre**

**Tình huống**: *Sao lưu file on-premises lên AWS*
→ **File Gateway**

### Điểm cần nhớ

**S3:**
- Tên bucket = duy nhất toàn cầu
- Object tối đa 5 TB (> 5 GB phải dùng multipart)
- Durability 11 số 9, availability 99.99% (Standard)
- Versioning chống xoá nhầm
- Transfer Acceleration cho upload đường xa

**EBS:**
- Gắn với một AZ (không phải cấp Region)
- Snapshot lưu trong S3 (incremental)
- gp3/io2 = SSD (boot volume, database)
- st1/sc1 = HDD (big data, không boot được)
- Tối đa 64 TB mỗi volume

**EFS:**
- Cấp Region, mặc định Multi-AZ
- Tự động mở rộng tới petabyte
- Dùng bao nhiêu trả bấy nhiêu
- Chỉ Linux (NFSv4.1)
- Mount được vào hàng nghìn instance

**Snow Family:**
- Snowcone: 8-14 TB
- Snowball: 42-80 TB
- Snowmobile: 100 PB
- Dùng khi truyền qua mạng mất > 1 tuần

### Bảng từ khoá trong đề

| Từ khoá trong đề | Dịch vụ |
|------------------|---------|
| "Object storage" | S3 |
| "Block storage for EC2" | EBS |
| "Shared file system (Linux)" | EFS |
| "Windows file shares" | FSx for Windows |
| "HPC, high performance" | FSx for Lustre |
| "Archive, lowest cost" | S3 Glacier Deep Archive |
| "Offline data transfer" | Snow Family |
| "Hybrid cloud storage" | Storage Gateway |
| "Multipart upload" | S3 (object > 100 MB) |
| "11 nines durability" | S3 |
| "Provisioned IOPS" | EBS io2/io1 |

---

## 📝 Câu Hỏi Luyện Tập

### Câu Hỏi 1
**Một công ty cần lưu 500 TB dữ liệu lưu trữ, mỗi năm chỉ đọc một lần. Ưu tiên hàng đầu là chi phí. Nên dùng giải pháp nào?**

A) S3 Standard  
B) S3 Glacier Flexible Retrieval  
C) S3 Glacier Deep Archive  
D) EBS Cold HDD

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

S3 Glacier Deep Archive là storage class rẻ nhất, rất hợp cho dữ liệu hiếm khi đọc (một, hai lần mỗi năm). Thời gian lấy dữ liệu 12-48 giờ, chấp nhận được với tình huống này.
</details>

### Câu Hỏi 2
**Ứng dụng cần một hệ thống file dùng chung mà nhiều EC2 instance Linux ở các Availability Zone khác nhau truy cập được. Nên dùng dịch vụ nào?**

A) Amazon S3  
B) Amazon EBS  
C) Amazon EFS  
D) Instance Store

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

Amazon EFS cung cấp hệ thống file NFS dùng chung, nhiều EC2 instance ở các AZ khác nhau mount được. EBS gắn với một AZ và thường chỉ attach vào một instance.
</details>

### Câu Hỏi 3
**Một công ty cần chuyển 50 TB dữ liệu từ data center on-premises lên AWS. Băng thông hạn chế (10 Mbps). Giải pháp phù hợp nhất là gì?**

A) Dùng AWS Direct Connect  
B) Upload qua S3 Transfer Acceleration  
C) Dùng AWS Snowball Edge  
D) Dùng AWS DataSync

<details>
<summary>Xem Đáp Án</summary>

**Đáp án: C**

Ở 10 Mbps, truyền 50 TB mất khoảng 46 ngày. AWS Snowball Edge sinh ra cho tình huống này: thiết bị được gửi tới khách hàng, nạp dữ liệu tại chỗ rồi gửi trả về AWS.
</details>

---

## 🔗 Tài Liệu Bổ Sung

- [S3 User Guide](https://docs.aws.amazon.com/s3/)
- [EBS User Guide](https://docs.aws.amazon.com/ebs/)
- [EFS User Guide](https://docs.aws.amazon.com/efs/)
- [Storage Gateway Guide](https://docs.aws.amazon.com/storagegateway/)

---

**Thời gian học ước tính**: 6-8 giờ  
**Độ khó**: ⭐⭐⭐

[⬅️ Trước: Compute](../03-Compute/README.md) | [Tiếp: Database ➡️](../05-Database/README.md) | [📚 Trang chính](../README.md)
