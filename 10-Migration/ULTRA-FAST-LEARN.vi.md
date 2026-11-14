# 10: Di Chuyển và Truyền Tải Dữ Liệu (Migration & Transfer) - Tóm tắt Siêu Tốc 🚀

## Chiến Lược 6R Di Chuyển Lên Đám Mây (6 R's Migration Strategies)

1. **Rehost ("Lift-and-Shift")**:
   - Di chuyển nguyên trạng hệ thống (máy ảo VM, server vật lý $\rightarrow$ Amazon EC2).
   - **Nhanh nhất**, ít rủi ro nhất, không cần thay đổi kiến trúc mã nguồn.
   - Công cụ chính: **AWS Application Migration Service (MGN)**.

2. **Replatform ("Lift-Tinker-and-Shift")**:
   - Tối ưu hóa nhẹ một số thành phần nền tảng mà không đổi code lõi (Ví dụ: Chuyển Database tự cài trên EC2 sang dịch vụ quản lý **Amazon RDS**).

3. **Repurchase ("Drop-and-Shop")**:
   - Từ bỏ phần mềm hiện tại và chuyển sang mua/thuê sản phẩm SaaS mới (Ví dụ: CRM tự dựng $\rightarrow$ Salesforce, Email Exchange $\rightarrow$ Office 365).

4. **Refactor / Re-architect**:
   - Viết lại hoặc tái cấu trúc mã nguồn để tận dụng tối đa kiến trúc đám mây Cloud-Native (Monolith $\rightarrow$ Microservices, Serverless với Lambda/DynamoDB).
   - Đem lại nhiều giá trị và tối ưu chi phí nhất nhưng tốn kém thời gian và nhân lực nhất.

5. **Retire**:
   - Tắt và loại bỏ các ứng dụng hoặc máy chủ không còn được sử dụng để tiết kiệm chi phí.

6. **Retain (Revisit)**:
   - Giữ lại hệ thống on-premises (do rào cản pháp lý, độ trễ, hoặc chưa sẵn sàng) và xem xét di chuyển sau.

---

## Dịch vụ Di Chuyển Cơ Sở Dữ Liệu AWS DMS (Database Migration Service)

### Khái niệm Cốt lõi về DMS
- Di chuyển cơ sở dữ liệu lên AWS nhanh chóng, bảo mật với **thời gian gián đoạn (Downtime) gần như bằng 0**.
- **Cơ sở dữ liệu nguồn vẫn hoạt động bình thường** và phục vụ khách hàng trong suốt quá trình đồng bộ.
- Hỗ trợ di chuyển:
  - **Homogeneous (Đồng nhất)**: Cùng loại engine (Oracle $\rightarrow$ Oracle, MySQL $\rightarrow$ Aurora MySQL).
  - **Heterogeneous (Khác loại)**: Khác loại engine (Oracle $\rightarrow$ Aurora PostgreSQL, SQL Server $\rightarrow$ MySQL). Bắt buộc phải dùng công cụ **AWS Schema Conversion Tool (SCT)** để chuyển đổi cấu trúc schema và mã nguồn stored procedures trước.

### Các Chế độ Di chuyển của DMS
- **Full Load**: Tải toàn bộ dữ liệu hiện có 1 lần duy nhất.
- **CDC (Change Data Capture)**: Liên tục bắt và sao chép các giao dịch mới nhất theo thời gian thực cho đến thời điểm chuyển đổi chính thức (Cutover).
- **Full Load + CDC**: Tải dữ liệu ban đầu kết hợp sao chép giao dịch liên tục.

---

## Dịch vụ Truyền Tải Dữ Liệu AWS DataSync
- Tự động hóa truyền tải dữ liệu dung lượng lớn giữa hệ thống lưu trữ On-Premises (NFS, SMB, HDFS) và AWS (**Amazon S3, Amazon EFS, Amazon FSx**).
- Tốc độ truyền tải **nhanh gấp 10 lần** so với các công cụ mã nguồn mở truyền thống (rsync, cp) nhờ giao thức tối ưu hóa mạng của AWS.
- Cài đặt một DataSync Agent (máy ảo) tại On-Premises để nén dữ liệu, mã hóa và lập lịch đồng bộ định kỳ.

---

## Họ Thiết Bị Vận Chuyển Vật Lý AWS Snow Family
*Khi dung lượng dữ liệu quá lớn (> 10 TB) và băng thông mạng Internet bị hạn chế hoặc tốn kém, ta sử dụng thiết bị vật lý gửi qua đường bưu điện:*

- **AWS Snowcone**: Thiết bị nhỏ gọn, nhẹ (2.1 kg), chống va đập, dung lượng khả dụng **8 TB**, có cài sẵn DataSync Agent, hỗ trợ tính toán biên (Edge Computing).
- **AWS Snowball Edge**:
  - **Storage Optimized**: Dung lượng **80 TB** lưu trữ, 24 vCPUs.
  - **Compute Optimized**: Dung lượng **42 TB**, 52 vCPUs, tùy chọn GPU cho máy học / xử lý biên.
  - Có thể ghép cụm (Cluster) từ 5-10 thiết bị.
- **AWS Snowmobile**: Một container xe tải chuyên dụng kéo thẳng tới Data Center của khách hàng để di chuyển khối lượng dữ liệu khổng lồ cấp độ **Exabyte (lên tới 100 PB mỗi xe)**.

---

## AWS Application Migration Service (AWS MGN)
- Dịch vụ di chuyển máy chủ tự động thay thế cho SMS (Server Migration Service).
- Cài đặt AWS Replication Agent lên máy chủ vật lý, máy ảo VMware/Hyper-V hoặc đám mây khác.
- Sao chép liên tục dữ liệu ở cấp độ khối ổ đĩa (Block-level replication) sang AWS mà không gây gián đoạn hệ thống.

---

## Dịch vụ AWS Transfer Family
- Cung cấp cổng truyền file được quản lý hoàn toàn cho các giao thức truyền thống: **SFTP, FTPS, FTP**.
- Dữ liệu tải lên được lưu trữ trực tiếp vào **Amazon S3** hoặc **Amazon EFS**.
- Tích hợp mượt mà với hệ thống xác thực người dùng hiện có (Microsoft Active Directory, LDAP, Okta).

---

## Chiến Lược Khắc Phục Thảm Họa (Disaster Recovery - DR)

### RTO và RPO
- **RPO (Recovery Point Objective)**: Lượng dữ liệu tối đa chấp nhận bị mất (tính theo thời gian quay ngược về bản backup gần nhất).
- **RTO (Recovery Time Objective)**: Thời gian tối đa chấp nhận để phục hồi và đưa hệ thống hoạt động trở lại.

### 4 Chiến Lược DR Cốt Lõi (Sắp xếp theo Chi phí & Thời gian phục hồi)
1. **Backup & Restore**:
   - Chi phí rẻ nhất, thời gian phục hồi lâu nhất (hàng giờ đến hàng ngày). Sao lưu dữ liệu lên S3/Glacier, khi có sự cố mới dựng lại hạ tầng từ đầu.
2. **Pilot Light**:
   - Chỉ duy trì cơ sở dữ liệu cốt lõi hoạt động liên tục (với dữ liệu được đồng bộ hóa thời gian thực). Các server ứng dụng chỉ được bật lên khi có thảm họa. Thời gian phục hồi tính bằng chục phút.
3. **Warm Standby**:
   - Luôn duy trì một phiên bản thu nhỏ (Scaled-down version) của toàn bộ hệ thống đang chạy song song tại Region dự phòng. Khi có thảm họa, chỉ cần mở rộng (Scale up) năng lực xử lý. Phục hồi trong vài phút.
4. **Multi-Site Active-Active (Hot-Site)**:
   - Toàn bộ hệ thống chạy 100% công suất tại hai hoặc nhiều Region cùng lúc. Chuyển đổi dự phòng tức thì (**RTO gần bằng 0**), chi phí đắt đỏ nhất.

---

## Dịch Vụ Sao Lưu Tập Trung AWS Backup
- Quản lý sao lưu tập trung, tự động hóa theo chính sách (Policy-based) xuyên suốt các dịch vụ: **Amazon EC2, EBS, RDS, Aurora, DynamoDB, EFS, FSx, S3...**
- Hỗ trợ sao lưu đa tài khoản (Cross-Account Backup) và đa vùng (Cross-Region Backup) nhằm phòng chống tấn công Ransomware và thảm họa diện rộng.
