# HỆ THỐNG HỖ TRỢ LỰA CHỌN AI AGENT CHO DOANH NGHIỆP

## 1. Giới thiệu

Dự án xây dựng dashboard hỗ trợ doanh nghiệp phân tích, xếp hạng và khuyến nghị ứng dụng AI Agent trong nhóm ngành **Kinh doanh, tài chính và quản trị tổ chức**.

Giao diện sử dụng **light theme** với bảng màu xanh dương, nền sáng và độ tương phản cao để thuận tiện trình chiếu và chụp ảnh báo cáo.

Hệ thống sử dụng dữ liệu **WORKBank** kết hợp với hồ sơ doanh nghiệp để trả lời câu hỏi:

> Doanh nghiệp nên ưu tiên triển khai nhóm AI Agent nào trong điều kiện hiện tại?

## 2. Dữ liệu sử dụng

Nguồn dữ liệu: WORKBank của Stanford SALT Lab.

Dashboard tập trung vào hai nhóm nghề theo mã O*NET-SOC:

- `11`: Management Occupations.
- `13`: Business and Financial Operations Occupations.

Sau khi lọc và tổng hợp, dữ liệu phân tích gồm:

- 262 tác vụ.
- 33 nghề nghiệp.
- 8 nhóm AI Agent.
- 1.500 người lao động khảo sát.
- 53 chuyên gia đánh giá.

## 3. Các nhóm AI Agent

- Tài chính và Kế toán.
- Rủi ro và Tuân thủ.
- Nhân sự và Phát triển tài năng.
- Kinh doanh và Khách hàng.
- Vận hành và Chuỗi cung ứng.
- Chiến lược và Quản trị.
- Dữ liệu và Báo cáo.
- Quy trình Hành chính.

Các tác vụ được ánh xạ vào nhóm AI Agent bằng bộ quy tắc từ khóa do nhóm xây dựng. Đây là bước phân loại phục vụ phân tích, không phải nhãn gốc của WORKBank.

## 4. Cấu trúc dashboard

1. **Tổng quan dữ liệu:** trình bày phạm vi dữ liệu và phân bố tác vụ.
2. **Cấu hình và phương pháp:** hiển thị hồ sơ doanh nghiệp đang áp dụng, trọng số động và mô hình tính điểm.
3. **Phân tích trực quan:** minh họa quy trình vận hành, mức đóng góp của từng biến vào Decision Score và kết quả sau tính điểm.
4. **Xếp hạng AI Agent:** trình bày Top 3 và bảng tổng hợp Decision Score, Confidence, Estimated ROI.
5. **Khuyến nghị đầu tư:** đề xuất danh mục ưu tiên và phân tích kịch bản.

## 5. Phương pháp đánh giá

Hệ thống sử dụng các đặc trưng từ WORKBank:

- Automation Capacity Rating.
- Automation Desire Rating.
- Human Agency Scale Rating.
- Interpersonal Communication Requirement.
- Domain Expertise Requirement.
- Involved Uncertainty.

Trọng số được điều chỉnh theo mục tiêu, chiến lược và tiêu chí doanh nghiệp. Kết quả được tổng hợp thành:

- **Decision Score:** mức độ phù hợp tương đối của từng nhóm AI Agent.
- **Confidence Factor:** hệ số phản ánh quy mô mẫu tác vụ của nhóm.
- **Estimated ROI:** chỉ số ước lượng tương đối để hỗ trợ so sánh giữa các phương án. Chỉ số này không thay thế tỷ suất hoàn vốn tài chính được tính từ dữ liệu chi phí và lợi ích thực tế.

## 6. Cách chạy trên Visual Studio Code

### Cách 1: Chạy bằng file BAT

Nhấp đúp vào:

```text
CHAY_DASHBOARD.bat
```

### Cách 2: Chạy trong Terminal của VS Code

Mở thư mục dự án bằng VS Code, sau đó chạy:

```bash
python -m pip install -r requirements.txt
python -m streamlit run dashboard.py
```

Dashboard sẽ mở tại:

```text
http://localhost:8501
```

## 7. Cấu trúc thư mục

```text
AI_Agent_Business_DSS/
├── .streamlit/
│   └── config.toml
├── .vscode/
│   └── settings.json
├── .gitignore
├── dashboard.py
├── requirements.txt
├── CHAY_DASHBOARD.bat
├── domain_worker_desires.csv
├── domain_worker_metadata.csv
├── expert_rated_technological_capability.csv
├── task_statement_with_metadata.csv
└── README.md
```
