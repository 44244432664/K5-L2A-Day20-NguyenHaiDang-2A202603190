# Dataset Audit Report

Đã kiểm tra bộ frame tại máy và `sources.csv` ở thư mục gốc. Báo cáo này xác nhận cấu trúc file và
các trường trong danh sách nguồn; không xác minh độc lập giấy phép của video hoặc chất lượng nhãn.

## Results

- Danh sách nguồn có 10 dòng, mã clip duy nhất từ `c01` đến `c10`.
- Cả 10 clip được khai báo là Creative Commons; có URL nguồn và thông tin giấy phép/đồng ý.
- Hai clip overlap được chọn là `c02` và `c07`.
- Có 10 thư mục clip, mỗi thư mục gồm 20 ảnh JPEG: tổng cộng 200 frame.
- Tên và thứ tự frame đúng mẫu `team_cNN_001.jpg` đến `team_cNN_020.jpg`.
- Tất cả frame rộng 1280 px. `c01`-`c08` và `c10` có kích thước 1280×720; `c09` là 1280×960.
- Không phát hiện ảnh trùng khi so sánh mã SHA-256.
- Độ phủ cảnh theo nội dung khai báo trong `sources.csv`:

| Required Scene Type | Clip IDs in Manifest | Minimum | Metadata Result |
|---|---|---:|---|
| Giao lộ có đèn | c02, c08 | 2 | Đạt |
| Vạch làn rõ | c01, c03, c04, c06 | 2 | Đạt |
| Đường hẹp/vạch mờ/không vạch | c07, c08 | 2 | Đạt |
| Có nhiều biển báo | c03, c05, c08, c09 | 2 | Đạt |

Chạy lại kiểm tra từ thư mục gốc repo:

```powershell
python scripts/check_dataset.py
```

## Items Requiring Human Verification

1. Script chỉ xác nhận mỗi dòng có khai báo giấy phép; không xác nhận video tại URL thật sự mang giấy phép đó.
   Hãy mở từng URL, xác minh giấy phép và lưu bằng chứng trước khi phát hành.
2. `recorded_date` đang để trống ở tất cả các dòng. Trường này có thể để trống nếu không biết; bổ sung nếu xác minh được.
3. Độ phủ cảnh được suy ra từ chữ trong `sources.csv`; cần xem video để xác nhận phân loại cảnh.
4. Frame mẫu (ví dụ `c02` frame 001) có biển số đọc được. Làm mờ biển số, khuôn mặt và xoá thông tin GPS
   trước khi dùng ảnh trong slide, form hoặc tài liệu bên ngoài thư mục nhóm.
5. Video nguồn không có trên máy, vì vậy không thể kiểm tra lại thời lượng clip và xuất xứ từ video gốc.

## Data Quality Status

| Check | Status | Evidence / Remaining Work |
|---|---|---|
| QCD-25 — Nguồn | Chờ người xác minh | Có URL và khai báo giấy phép cho từng clip; cần xác minh từng giấy phép. |
| QCD-26 — Quyền riêng tư | Chờ xử lý trước khi chia sẻ | Làm mờ biển số/khuôn mặt và xoá GPS khỏi ảnh đưa ra ngoài thư mục nhóm. |
| QCD-27 — Quy cách | Đạt với frame tại máy | 200 frame; tên, thứ tự, chiều rộng và kiểm tra ảnh trùng đều đạt. |
| QC nhãn | Chưa thực hiện | Chưa có export CVAT độc lập và mẫu kiểm 60 nhãn. |

Kiểm tra cấu trúc frame đã đạt, nhưng chưa đủ để kết luận toàn bộ QCD-25/26/27 hoặc chất lượng gán nhãn đạt.
