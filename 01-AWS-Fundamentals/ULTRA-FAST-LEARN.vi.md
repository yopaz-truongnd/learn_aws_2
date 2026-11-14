# 01: AWS Fundamentals - Tóm Tắt Siêu Tốc (Ultra Fast Learning) 🚀

## Hạ tầng toàn cầu của AWS (AWS Global Infrastructure)
- **Regions (Vùng địa lý)**: Khu vực địa lý riêng biệt, hơn 30 vùng trên thế giới, dữ liệu ở yên tại vùng trừ khi bạn chủ động chuyển đi.
- **Availability Zones - AZs (Vùng khả dụng)**: Mỗi Region có từ 2 đến 6 AZ, tách biệt vật lý về mặt địa lý, kết nối với nhau bằng đường truyền băng thông cao, độ trễ cực thấp (< 1-2ms).
- **Edge Locations (Điểm biên)**: Hơn 400 điểm phục vụ CloudFront (CDN) & Route 53 (DNS) để lưu bộ nhớ đệm (caching) gần người dùng nhất.
- **Tiêu chí chọn Region (CPAS)**: Tuân thủ pháp lý (Compliance), Độ trễ tới người dùng (Latency/Proximity), Chi phí/Giá dịch vụ (Pricing), Dịch vụ có sẵn tại Region đó hay không (Service availability).

## Công cụ quản trị AWS (Management Tools)
- **AWS Management Console**: Giao diện đồ họa nền web.
- **AWS CLI**: Giao diện dòng lệnh, xác thực qua Access Key ID & Secret Access Key.
- **CloudShell**: Trình thông dịch shell tích hợp sẵn trên trình duyệt, miễn phí, đã cấu hình sẵn quyền.
- **AWS SDK**: Thư viện lập trình dành cho ứng dụng (Python/Boto3, Java, Node.js, Go...).
- **CloudFormation**: Quản lý hạ tầng dưới dạng mã (Infrastructure as Code - IaC).

## 6 Trụ cột của Well-Architected Framework
1. **Operational Excellence (Vận hành xuất sắc)**: Chạy, giám sát hệ thống và liên tục cải tiến quy trình. Tự động hóa tối đa.
2. **Security (Bảo mật)**: Bảo vệ dữ liệu, mã hóa (Encryption in-transit & at-rest), áp dụng nguyên tắc đặc quyền tối thiểu (Least Privilege).
3. **Reliability (Độ tin cậy)**: Khả năng tự phục hồi sau lỗi (Self-healing), thiết kế Multi-AZ, tự động co giãn (Auto Scaling).
4. **Performance Efficiency (Hiệu quả hiệu năng)**: Chọn đúng loại và cấu hình tài nguyên cho từng khối lượng công việc (Workload).
5. **Cost Optimization (Tối ưu hóa chi phí)**: Tránh chi phí lãng phí, chỉ trả tiền cho tài nguyên thực tế sử dụng.
6. **Sustainability (Bền vững môi trường)**: Giảm thiểu tác động tiêu cực đến môi trường, tối ưu hóa mức sử dụng năng lượng.

## Mô hình đồng chịu trách nhiệm bảo mật (Shared Responsibility Model)
- **AWS chịu trách nhiệm bảo mật CHO đám mây (Security OF the Cloud)**:
  - An ninh vật lý của các trung tâm dữ liệu.
  - Phần cứng (Hardware) máy chủ, cáp mạng, thiết bị lưu trữ.
  - Lớp ảo hóa hạ tầng (Hypervisor).
- **KHÁCH HÀNG chịu trách nhiệm bảo mật TRONG đám mây (Security IN the Cloud)**:
  - Dữ liệu khách hàng và quyền truy cập (IAM).
  - Cấu hình tường lửa (Security Groups, Network ACLs).
  - Bản vá hệ điều hành (OS patching) trên EC2.
  - Mã hóa dữ liệu (Encryption) ở cả trạng thái lưu trữ và truyền tải.

## Quản trị tài khoản AWS (AWS Account Management)
- **Root User**: Tài khoản gốc tạo bằng Email + Password. Bắt buộc bật MFA, **tuyệt đối không dùng cho công việc hàng ngày**.
- **AWS Organizations**: Quản lý tập trung nhiều tài khoản, gom hóa đơn thanh toán chung (Consolidated Billing), áp dụng SCP.
- **AWS Control Tower**: Thiết lập môi trường đa tài khoản tự động theo chuẩn Best Practices (Landing Zone, Account Factory, Guardrails).
- **Service Control Policies (SCPs)**: Chính sách kiểm soát trần quyền hạn tối đa của các tài khoản thành viên.
- **AWS RAM (Resource Access Manager)**: Chia sẻ tài nguyên an toàn giữa các tài khoản mà không cần nhân bản tài nguyên.

### AWS Organizations - Điểm cốt lõi cần nhớ
- **Management Account (Tài khoản gốc/chủ)**: Chi trả toàn bộ hóa đơn, **KHÔNG bị ảnh hưởng bởi SCP**, nắm toàn quyền kiểm soát.
- **Member Accounts (Tài khoản thành viên)**: Chịu sự chi phối của SCP, kế thừa chính sách từ OU cha.
- **OUs (Organizational Units)**: Các nhóm tài khoản dạng cây thư mục, tối đa 5 cấp độ sâu.
- **Consolidated Billing (Gộp hóa đơn)**: Một hóa đơn duy nhất, hưởng chiết khấu theo tổng dung lượng (Volume Discount), chia sẻ suất Reserved Instances (RI) và Savings Plans giữa các tài khoản.

### SCPs (Service Control Policies) - TRỌNG TÂM ĐỀ THI ⭐
- ❌ **KHÔNG** cấp thêm quyền (chỉ dùng để chặn/giới hạn trần quyền).
- ❌ **KHÔNG** áp dụng lên Management Account.
- ✅ **ĐẶT RA TRẦN QUYỀN HẠN TỐI ĐA** mà tài khoản con có thể thực hiện.
- ✅ **GHI ĐÈ LÊN IAM** của tài khoản thành viên (dù IAM của tài khoản con có quyền `AdministratorAccess`, nếu SCP chặn thì vẫn bị chặn).
- ✅ **Công thức quyền thực tế**: `Effective Permissions = Quyền IAM VÀ Quyền SCP`.

**Tình huống thi thường gặp:**
- Giới hạn Region: Chặn hành động triển khai tài nguyên bên ngoài các Region được chỉ định.
- Bắt buộc mã hóa: Chặn tạo EBS volume hoặc S3 bucket không bật mã hóa.
- Bảo vệ dữ liệu giám sát: Chặn xóa hoặc tắt CloudTrail.
- Chặn rời tổ chức: Chặn lệnh `LeaveOrganization`.

### AWS Control Tower
- **Bản chất**: Công cụ tự động hóa triển khai mô hình đa tài khoản nâng cao dựa trên AWS Organizations.
- **Landing Zone**: Môi trường hạ tầng nền tảng chuẩn mực, an toàn theo Best Practices.
- **Account Factory**: Tự động tạo và chuẩn hóa tài khoản mới chỉ với vài click.
- **Guardrails (Rào chắn an toàn)**: Gồm Guardrails bắt buộc (luôn bật) và tùy chọn (phát hiện hoặc ngăn chặn vi phạm).
- **Khi nào chọn trong bài thi**: Doanh nghiệp muốn thiết lập môi trường nhiều tài khoản nhanh chóng, chuẩn mực theo khuyến nghị AWS, giảm thiểu cấu hình thủ công.

### AWS RAM (Resource Access Manager)
- **Chia sẻ được**: Subnet của VPC, Transit Gateway, Route 53 Resolver Rules, Aurora DB Clusters, AWS License Manager.
- **Tình huống thi phổ biến nhất**: Chia sẻ Subnet của một VPC dùng chung giữa các tài khoản trong cùng tổ chức.
- **Lợi ích**: Tập trung quản trị hạ tầng mạng (Network), tránh lãng phí tạo nhiều VPC giống nhau, tiết kiệm chi phí peering/NAT.
- **Chi phí**: Dịch vụ AWS RAM hoàn toàn **miễn phí**.

## Các nhóm dịch vụ AWS cốt lõi (Bắt buộc phải thuộc)
- **Compute (Điện toán)**: EC2, Lambda, ECS, EKS, Fargate, Elastic Beanstalk.
- **Storage (Lưu trữ)**: S3, EBS, EFS, AWS Storage Gateway.
- **Database (Cơ sở dữ liệu)**: RDS, DynamoDB, Aurora, ElastiCache, Redshift.
- **Networking (Mạng)**: VPC, Route 53, CloudFront, Direct Connect.
- **Security (Bảo mật)**: IAM, KMS, WAF, Shield, GuardDuty, Secrets Manager.
- **Application Integration (Tích hợp ứng dụng)**: SQS, SNS, EventBridge, Step Functions.
- **Analytics (Phân tích dữ liệu)**: Athena, Kinesis, EMR, AWS Glue, QuickSight.

## Mẹo làm bài thi nhanh (Quick Exam Tips)
- **1 Region** = Tối thiểu từ 3 Availability Zones (AZs) trở lên.
- **1 AZ** = Một hoặc nhiều trung tâm dữ liệu (Data Centers) riêng biệt.
- **Edge Location** = Bộ nhớ đệm CloudFront phân phối nội dung tĩnh/động toàn cầu.
- **Gói hỗ trợ AWS (Support Plans)**:
  - Basic: Miễn phí, chỉ hỗ trợ billing/account.
  - Developer: Từ $29/tháng, hỗ trợ kỹ thuật trong giờ hành chính.
  - Business: Từ $100/tháng, hỗ trợ kỹ thuật 24/7, phản hồi trong vòng < 1h cho sự cố nghiêm trọng.
  - Enterprise: Từ $15.000/tháng, có riêng Quản lý kỹ thuật (TAM - Technical Account Manager).
- **Theo dõi chi phí**: Dùng **AWS Cost Explorer** (dự báo và phân tích xu hướng chi phí), **AWS Budgets** (đặt ngưỡng cảnh báo ngân sách khi chi phí thực tế hoặc dự báo vượt ngưỡng), **Cost Allocation Tags** (gắn thẻ để phân bổ chi phí theo phòng ban/dự án).
