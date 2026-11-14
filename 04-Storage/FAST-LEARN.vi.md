# ⚡ Học Nhanh - Dịch Vụ Lưu Trữ (Storage Services)

> **Thời gian hoàn thành**: 60–75 phút | **Tỷ trọng đề thi**: ~15–20% (Kiến thức xuất hiện dày đặc trong đề thi SAA-C03)

---

## 🎯 Bảng chọn dịch vụ lưu trữ (Quy tắc SEFI)

```
LƯU TRỮ ĐỐI TƯỢNG (File ảnh, video, dữ liệu tĩnh)? ─────► Amazon S3
LƯU TRỮ KHỐI MẠNG (Cài hệ điều hành, Database)? ────────► Amazon EBS
LƯU TRỮ HỆ THỐNG TỆP CHIA SẺ DÙNG CHUNG (Linux)? ───────► Amazon EFS
LƯU TRỮ HỆ THỐNG TỆP WINDOWS / ACTIVE DIRECTORY? ───────► Amazon FSx for Windows
LƯU TRỮ LÂU NĂM GIÁ SIÊU RẺ (Sao lưu 5–10 năm)? ────────► S3 Glacier Deep Archive
LƯU TRỮ TẠM THỜI TỐC ĐỘ CỰC CAO (Mất khi tắt máy)? ─────► Instance Store
```

**Mẹo ghi nhớ: "SEFI" = S3, EBS, FSx/EFS, Ice (Glacier)**

---

## 📊 Bảng so sánh các hạng lưu trữ S3 (Cực kỳ quan trọng!)

| Hạng lưu trữ | Thời gian lấy dữ liệu | Tính sẵn sàng | Thời hạn tối thiểu | Tình huống sử dụng chuẩn đề thi | Chi phí lưu trữ |
|---|---|---|---|---|:---:|
| **Standard** | Ngay lập tức | 99.99% | Không | Dữ liệu truy cập hàng ngày (Hot data) | $$$$ |
| **Intelligent-Tiering** | Ngay lập tức | 99.9% | 30 ngày | **Mô hình truy cập không xác định hoặc biến động** | $$$ |
| **Standard-IA** | Ngay lập tức | 99.9% | 30 ngày | Ít truy cập nhưng khi cần là phải có ngay lập tức | $$ |
| **One Zone-IA** | Ngay lập tức | 99.5% | 30 ngày | Dữ liệu phụ, có thể tạo lại, chỉ lưu trong 1 AZ | $ |
| **Glacier Instant** | Ngay lập tức (mili-giây) | 99.9% | 90 ngày | Dữ liệu lưu trữ dạng Archive nhưng cần xem ngay | $ |
| **Glacier Flexible** | Vài phút đến 12 giờ | 99.99% | 90 ngày | Sao lưu định kỳ hàng quý, hiếm khi xem lại | $ |
| **Glacier Deep Archive** | 12 đến 48 giờ | 99.99% | 180 ngày | Lưu trữ tuân thủ pháp luật (7–10 năm), **RẺ NHẤT AWS** | ¢ (siêu rẻ) |

---

## 💾 So sánh các loại ổ đĩa Amazon EBS (GISP)

| Loại Volume | Công nghệ | IOPS tối đa | Băng thông | Mục đích sử dụng trong đề thi | Có làm ổ Boot được không? |
|---|---|---|---|---|:---:|
| **gp3** | General SSD | 16.000 | 1.000 MB/s | Hầu hết mọi ứng dụng, chi phí rẻ hơn gp2 tới 20% | ✅ **ĐƯỢC** |
| **gp2** | General SSD | 16.000 | 250 MB/s | Thế hệ cũ (IOPS phụ thuộc kích thước ổ) | ✅ **ĐƯỢC** |
| **io2 / io1** | Provisioned SSD | 64.000–256.000 | 4.000 MB/s | **Cơ sở dữ liệu lớn (Oracle, SQL Server) đòi hỏi > 16.000 IOPS** | ✅ **ĐƯỢC** |
| **st1** | Throughput HDD | 500 | 500 MB/s | Xử lý Big Data, MapReduce, đọc/ghi file log tuần tự lớn | ❌ **KHÔNG** |
| **sc1** | Cold HDD | 250 | 250 MB/s | Dữ liệu nguội, hiếm khi đọc, tối ưu chi phí dung lượng lớn | ❌ **KHÔNG** |

---

## 🔥 Các chủ đề trọng tâm trong đề thi

### 1. Phân biệt EBS vs EFS vs Instance Store
| Tiêu chí | Amazon EBS | Amazon EFS | Instance Store |
|---|---|---|---|
| **Dạng lưu trữ** | Block Storage (Khối) | File Storage (Tệp chia sẻ) | Block Storage (Khối vật lý) |
| **Số máy gắn đồng thời** | 1 máy ảo EC2 duy nhất* | **Hàng trăm máy ảo đọc/ghi đồng thời** | 1 máy ảo duy nhất |
| **Phạm vi mạng** | **Bị khóa trong 1 AZ duy nhất** | **Multi-AZ (đa vùng khả dụng)** | Cố định theo máy chủ mẹ (1 AZ) |
| **Độ bền bỉ dữ liệu** | Bền bỉ (tồn tại khi Stop/Terminate) | Bền bỉ (tự động sao lưu đa AZ) | **MẤT TOÀN BỘ khi Stop hoặc Terminate** |
| **Hệ điều hành hỗ trợ** | Windows và Linux | **Chỉ hỗ trợ Linux** (NFSv4.1) | Windows và Linux |
| **Tình huống sử dụng** | Ổ đĩa cài hệ điều hành, Database | Chia sẻ file web, WordPress, Media upload | Bộ nhớ đệm (Cache), buffer tạm thời |

*\*Lưu ý: Dòng io1/io2 hỗ trợ tính năng Multi-Attach cho phép tối đa 16 máy ảo trong CÙNG 1 AZ gắn đồng thời.*

### 2. Mô hình nhất quán dữ liệu của S3 (Strong Consistency)
- Kể từ tháng 12/2020, Amazon S3 hỗ trợ **Strong Read-After-Write Consistency** cho tất cả các thao tác PUT, LIST, DELETE:
  - Khi bạn vừa tải (PUT) một file mới lên S3 ➜ Đọc lại ngay lập tức sẽ thấy file mới 100%.
  - Khi bạn xóa (DELETE) một file ➜ Đọc lại ngay lập tức sẽ nhận mã 404 Not Found.

### 3. Tối ưu chi phí bằng S3 Lifecycle Rules
```
Chu kỳ vòng đời mẫu chuẩn kiến trúc AWS:
Ngày 0  : Tạo file ➔ Lưu tại S3 Standard (phục vụ truy cập thường xuyên)
Ngày 30 : Tự động chuyển ➔ S3 Standard-IA (tiết kiệm chi phí lưu trữ)
Ngày 90 : Tự động chuyển ➔ S3 Glacier Flexible Retrieval (lưu trữ dạng archive)
Ngày 180: Tự động chuyển ➔ S3 Glacier Deep Archive (lưu trữ bảo tồn 7 năm)
Ngày 2555 (7 năm): Tự động xóa vĩnh viễn (Expiration)
```

### 4. Tăng tốc độ và truyền tải dữ liệu S3
- **Multipart Upload**: Chia nhỏ file thành nhiều phần tải lên song song. **Bắt buộc** với file > 5 GB, **khuyến nghị** với file > 100 MB.
- **S3 Transfer Acceleration**: Người dùng ở xa gửi dữ liệu vào Edge Location gần nhất của CloudFront, sau đó dữ liệu đi trên mạng cáp quang riêng tốc độ cao của AWS về bucket S3.
- **S3 Byte-Range Fetches**: Tải song song từng khoảng byte dữ liệu của file lớn để tăng tốc độ tải về.

---

## 💡 Các tình huống đề thi thực tế (Exam Scenarios)

### Tình huống 1: Tối ưu chi phí cho dữ liệu biến động không rõ quy luật
- **Đề bài**: Công ty lưu trữ hàng triệu tài liệu nhưng không biết trước tài liệu nào sẽ được đọc thường xuyên và tài liệu nào bị bỏ quên.
- ✅ **ĐÁP ÁN**: Chọn hạng lưu trữ **S3 Intelligent-Tiering** (AWS tự động giám sát và chuyển đổi giữa các tầng truy cập mà không mất phí phạt lấy dữ liệu).

### Tình huống 2: Chia sẻ dữ liệu giữa nhiều máy chủ Web
- **Đề bài**: Một cụm gồm 20 máy chủ EC2 chạy WordPress trải rộng trên 3 Availability Zones cần cùng truy cập vào một thư mục chứa ảnh mã nguồn chung.
- ✅ **ĐÁP ÁN**: Chọn **Amazon EFS** (Hỗ trợ Multi-AZ và gắn đồng thời cho nhiều máy ảo Linux).

### Tình huống 3: Hệ thống tệp dùng chung cho máy ảo Windows
- **Đề bài**: Một ứng dụng kế toán chạy trên cụm máy chủ Windows Server cần ổ đĩa chia sẻ mạng tích hợp Microsoft Active Directory và giao thức SMB.
- ✅ **ĐÁP ÁN**: Chọn **Amazon FSx for Windows File Server** (EFS không hỗ trợ Windows).

### Tình huống 4: Bảo vệ dữ liệu S3 trước nguy cơ bị xóa nhầm hoặc tấn công Ransomware
- **Đề bài**: Doanh nghiệp cần ngăn chặn tuyệt đối việc nhân viên hoặc kẻ tấn công xóa mất các file hóa đơn quan trọng trong S3.
- ✅ **ĐÁP ÁN**: Bật **S3 Versioning** kết hợp **MFA Delete** hoặc sử dụng tính năng **S3 Object Lock** (chế độ WORM - Write Once, Read Many).

### Tình huống 5: Sao lưu ổ đĩa EBS sang Region khác để làm Disaster Recovery
- **Đề bài**: Yêu cầu tạo bản sao lưu định kỳ của ổ đĩa EC2 và lưu trữ tại một Region thứ hai.
- ✅ **ĐÁP ÁN**: Tạo **EBS Snapshot** (lưu trên S3), sau đó dùng tính năng **Copy Snapshot** để sao chép sang Destination Region.

---

## 🎯 Bài tập phản xạ nhanh (Tự kiểm tra)

1. Dung lượng tối đa của một file đối tượng (object) lưu trên S3 là bao nhiêu? ➜ **Đáp án: 5 TB** (Một lệnh PUT đơn lẻ tối đa 5 GB).
2. Khi file tải lên S3 có dung lượng trên 5 GB thì bắt buộc phải dùng tính năng gì? ➜ **Đáp án: Multipart Upload**.
3. Amazon EFS có hỗ trợ hệ điều hành Windows không? ➜ **Đáp án: KHÔNG** (Chỉ Linux qua giao thức NFS; Windows phải dùng FSx).
4. Dịch vụ nào cung cấp hệ thống tệp siêu tốc hàng trăm GB/s cho tính toán hiệu năng cao HPC và Machine Learning? ➜ **Đáp án: Amazon FSx for Lustre**.
5. Ổ đĩa EBS loại nào đáp ứng được yêu cầu hiệu năng 50.000 IOPS của cơ sở dữ liệu quan hệ? ➜ **Đáp án: io2 hoặc io1 (Provisioned IOPS SSD)**.
6. Thời gian lưu trữ tối thiểu tính tiền của S3 Glacier Deep Archive là bao nhiêu ngày? ➜ **Đáp án: 180 ngày**.
