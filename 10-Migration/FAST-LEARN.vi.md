# ⚡ Học Nhanh - Di Chuyển và Truyền Tải Dữ Liệu (Migration & Transfer)

> **Thời gian hoàn thành**: 40-50 phút | **Trọng số bài thi**: ~8-12%

## 🎯 Các Khái Niệm Bắt Buộc Phải Biết (5 Phút)

### Bộ Lựa Chọn Dịch Vụ Di Chuyển (SDASMAD)
```
CƠ SỞ DỮ LIỆU? → AWS DMS (Database Migration Service)
MÁY CHỦ VẬT LÝ / MÁY ẢO? → AWS MGN (Application Migration Service)
DỮ LIỆU KHỦNG VẬN CHUYỂN VẬT LÝ? → AWS Snow Family (Snowcone, Snowball, Snowmobile)
ĐỒNG BỘ FILE NỘI BỘ VÀO CLOUD? → AWS DataSync, AWS Storage Gateway
CHUYỂN FILE QUA GIAO THỨC SFTP/FTP? → AWS Transfer Family
KHÁM PHÁ VÀ LẬP KẾ HOẠCH HẠ TẦNG? → AWS Application Discovery Service, Migration Hub
```

**Mẹo ghi nhớ**: *"Snow Delivers, DMS Migrates, DataSync Syncs, Storage Gateway Gates"*

---

## 📊 Bảng Tra Cứu Nhanh

### Bảng So Sánh Thiết Bị AWS Snow Family
| Thiết bị | Dung lượng lưu trữ | Ca sử dụng chính | Khả năng di động / Tốc độ |
|---|---|---|---|
| **AWS Snowcone** | 8 TB (HDD) hoặc 14 TB (SSD) | Xử lý biên (Edge), IoT, chuyển dữ liệu nhỏ | Siêu nhỏ gọn (2.1 kg, bỏ vừa balo) |
| **Snowball Edge Storage** | 80 TB lưu trữ | Di chuyển dữ liệu lớn cấp Petabyte | Thiết bị vali chống va đập, gửi bưu điện |
| **Snowball Edge Compute**| 42 TB + GPU | Tính toán biên, huấn luyện ML tại chỗ | Tích hợp vCPUs + GPU mạnh mẽ |
| **AWS Snowmobile** | **100 PB** (Petabyte) | Đóng cửa trung tâm dữ liệu, quy mô Exabyte | Xe container chuyên dụng kéo tới tận nơi |

**Quy tắc ra quyết định**: Nếu truyền file qua Internet mất **hơn 1 tuần** $\rightarrow$ Hãy chọn thiết bị **Snow Family**.

### Ma trận Dịch vụ Di chuyển & Lưu trữ Lai
| Dịch vụ | Đối tượng di chuyển | Hướng dữ liệu | Ca sử dụng tiêu biểu |
|---|---|---|---|
| **AWS DMS** | Cơ sở dữ liệu | On-prem $\leftrightarrow$ AWS | Di chuyển DB đồng nhất hoặc khác loại không gián đoạn |
| **AWS DataSync** | Tệp tin (NFS/SMB) | On-prem $\leftrightarrow$ AWS | Đồng bộ định kỳ hoặc chuyển 1 lần lên S3/EFS/FSx |
| **AWS Transfer Family** | Giao thức SFTP/FTPS/FTP | Client $\rightarrow$ S3/EFS | Khách hàng bên ngoài tải file qua SFTP vào đám mây |
| **AWS Storage Gateway** | Lưu trữ lai (Hybrid) | On-prem $\leftrightarrow$ S3 | Cầu nối lưu trữ tại chỗ có cache cục bộ và backup lên S3 |
| **AWS MGN** | Toàn bộ máy chủ / VMs | On-prem $\rightarrow$ EC2 | Di chuyển Rehost ("Lift-and-Shift") tự động |

---

## 🔥 Các Chủ Đề Nóng Thường Gặp Trong Đề Thi

### 1. Chi Tiết Chuyên Sâu về AWS DMS (Database Migration Service)
```
CÁC NĂNG LỰC CỐT LÕI:
├── Homogeneous Migration (Đồng nhất: Oracle → Oracle, MySQL → MySQL)
│   └── Không cần công cụ chuyển đổi, DMS tự thực hiện trực tiếp.
├── Heterogeneous Migration (Khác loại: Oracle → PostgreSQL, SQL Server → Aurora)
│   └── BẮT BUỘC dùng thêm AWS Schema Conversion Tool (SCT) để chuyển đổi schema & stored procedures.
├── One-Time Migration: Di chuyển toàn bộ dữ liệu 1 lần (Full Load).
├── Continuous Replication (CDC): Bắt giữ thay đổi theo thời gian thực (Change Data Capture).
└── Zero-Downtime: Cơ sở dữ liệu nguồn VẪN HOẠT ĐỘNG BÌNH THƯỜNG trong suốt quá trình đồng bộ!
```

---

### 2. Thiết Bị Lưu Trữ Vật Lý AWS Snow Family
```
CÁCH TÍNH THỜI GIAN TRUYỀN DỮ LIỆU:
- Dung lượng 100 TB truyền qua đường truyền 100 Mbps sẽ mất ~100 ngày!
- Với cùng 100 TB đó, dùng Snowball Edge gửi qua bưu điện chỉ mất ~1 tuần.

SNOWCONE:
├── 8 TB dung lượng, nặng 2.1 kg, chạy bằng pin/sạc USB-C.
├── Có cài sẵn AWS DataSync Agent.
└── Phù hợp cho trạm quan trắc xa xôi, thiết bị bay không người lái, quân sự.

SNOWBALL EDGE:
├── Storage Optimized: 80 TB ổ đĩa, 24 vCPUs.
├── Compute Optimized: 42 TB ổ đĩa, 52 vCPUs + GPU tùy chọn.
└── Hỗ trợ chạy máy ảo EC2 và Lambda trực tiếp tại vùng biên không có mạng Internet.

SNOWMOBILE:
├── Xe tải container bọc thép dài 13.7 mét, dung lượng lên tới 100 PB.
└── Có bảo vệ vũ trang, camera giám sát 24/7 và định vị GPS.
```

---

### 3. Phân Loại 3 Dạng Cổng AWS Storage Gateway
| Loại Gateway | Giao diện giao tiếp | Cơ chế lưu trữ | Ca sử dụng tiêu biểu |
|---|---|---|---|
| **S3 File Gateway** | NFS hoặc SMB | Lưu file trực tiếp dưới dạng Object trên Amazon S3 | Mở rộng chia sẻ file nội bộ không giới hạn lên S3 |
| **Volume Gateway** | iSCSI Block Storage | **Cached Volumes**: Dữ liệu chính trên S3, cache cục bộ<br>**Stored Volumes**: Dữ liệu chính tại chỗ, backup snapshot lên S3 | Cấp ổ đĩa ảo DAS/SAN cho máy chủ on-premises |
| **Tape Gateway** | iSCSI VTL | Giả lập thư viện băng từ ảo, lưu trữ sang Glacier | Thay thế hệ thống băng từ vật lý cũ bằng đám mây |

---

### 4. AWS DataSync vs AWS Storage Gateway
- **AWS DataSync**: Thiết kế cho các tác vụ **di chuyển dữ liệu 1 lần (One-time migration)** hoặc **đồng bộ hàng loạt theo lịch trình**. Băng thông lên tới 10 Gbps, tự động nén, mã hóa và kiểm tra tính toàn vẹn (Data Integrity Verification).
- **AWS Storage Gateway**: Thiết kế cho nhu cầu **lưu trữ lai liên tục hàng ngày (Continuous Hybrid Storage)** với bộ đệm Local Cache để truy cập tệp tin thường dùng với độ trễ nội mạng LAN cực thấp.

---

## 💡 Các Tình Huống Kinh Điển Trong Đề Thi (Common Scenarios)

### Tình huống 1: Di chuyển Database Oracle on-prem sang RDS PostgreSQL không gián đoạn
**Câu hỏi**: Cần chuyển đổi cơ sở dữ liệu từ Oracle sang PostgreSQL trên AWS với thời gian downtime tối thiểu.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **AWS Schema Conversion Tool (SCT)** để chuyển đổi cấu trúc bảng/schema $\rightarrow$ Sử dụng **AWS DMS với tính năng CDC (Change Data Capture)** để đồng bộ dữ liệu liên tục.

### Tình huống 2: Di chuyển 80 TB dữ liệu với đường truyền Internet 100 Mbps chậm chạp
**Câu hỏi**: Công ty có 80 TB dữ liệu cần chuyển lên S3 nhưng mạng Internet quá chậm (mất nhiều tháng).  
**✅ ĐÁP ÁN ĐÚNG**: Đặt một thiết bị **AWS Snowball Edge Storage Optimized (80 TB)** để chép dữ liệu cục bộ rồi gửi bưu điện về AWS (chỉ mất khoảng 1 tuần).

### Tình huống 3: Đối tác bên thứ ba cần tải file lên S3 qua giao thức SFTP
**Câu hỏi**: Các nhà cung cấp đối tác chỉ biết dùng phần mềm SFTP client truyền thống để gửi dữ liệu vào hệ thống.  
**✅ ĐÁP ÁN ĐÚNG**: Triển khai **AWS Transfer Family** hỗ trợ endpoint SFTP trỏ trực tiếp đích lưu trữ vào Amazon S3 bucket.

### Tình huống 4: Di chuyển toàn bộ trung tâm dữ liệu 500 máy chủ lên AWS
**Câu hỏi**: Doanh nghiệp muốn nâng và chuyển (Lift-and-Shift) toàn bộ các máy chủ vật lý và máy ảo VMware lên EC2 với thời gian gián đoạn tối thiểu.  
**✅ ĐÁP ÁN ĐÚNG**: Sử dụng **AWS Application Migration Service (MGN)** (thay thế cho Server Migration Service - SMS đã cũ).

---

## 🚀 Ôn Tập Nhanh Trong 5 Phút (Quick Review)

### Cây Quyết Định Di Chuyển Lên Đám Mây
```
1. Bạn đang cần di chuyển đối tượng nào?
   - Cơ sở dữ liệu quan hệ/NoSQL → Chọn AWS DMS (+ SCT nếu khác hệ quản trị).
   - Hệ thống tệp tin NFS/SMB → Chọn AWS DataSync.
   - Toàn bộ máy chủ vật lý / máy ảo → Chọn AWS Application Migration Service (MGN).
   - Dung lượng dữ liệu cực lớn qua bưu điện → Chọn AWS Snow Family.
   - Giao thức SFTP/FTPS vào S3/EFS → Chọn AWS Transfer Family.

2. Đối với cơ sở dữ liệu:
   - Cùng loại (Oracle → Oracle, MySQL → MySQL) → Chỉ cần AWS DMS.
   - Khác loại (Oracle → PostgreSQL, SQL Server → Aurora) → Phải dùng SCT + DMS.

3. Đối với dung lượng dữ liệu truyền qua Snow:
   - Dưới 10-14 TB tại vùng xa → Snowcone.
   - Từ 10 TB đến vài chục Petabyte → Snowball Edge.
   - Trên 10 Petabyte (đóng cửa data center) → Snowmobile.
```

---

## 🎯 Kiểm Tra Nhanh Trước Khi Làm Đề

1. Công cụ nào bắt buộc phải dùng khi di chuyển cơ sở dữ liệu khác loại (Heterogeneous)? ➜ **AWS Schema Conversion Tool (SCT)**
2. Dung lượng khả dụng của thiết bị Snowball Edge Storage Optimized là bao nhiêu? ➜ **80 TB**
3. Dịch vụ nào tối ưu nhất để di chuyển tệp tin từ NFS Share on-prem sang Amazon EFS? ➜ **AWS DataSync**
4. AWS DMS có hỗ trợ sao chép liên tục các thay đổi dữ liệu thời gian thực không? ➜ **Có (thông qua tính năng CDC)**
5. Dung lượng tối đa của một xe tải container AWS Snowmobile là bao nhiêu? ➜ **100 PB**
6. AWS Transfer Family hỗ trợ những giao thức nào? ➜ **SFTP, FTPS, FTP**
7. Loại Storage Gateway nào cho phép lưu trữ và đọc object trực tiếp trên S3 qua giao thức SMB/NFS? ➜ **S3 File Gateway**
8. Di chuyển từ MySQL sang MySQL có cần dùng Schema Conversion Tool (SCT) không? ➜ **Không (Vì là di chuyển đồng nhất - Homogeneous)**
