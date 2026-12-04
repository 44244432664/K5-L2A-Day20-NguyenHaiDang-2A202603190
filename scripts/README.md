# Script Reference

Các script được dùng trong repo lớp `K5-L2A-Day20-SVM-Student` (Python thư viện chuẩn và `ffmpeg`):

| Script                            | Task | Purpose                                                                                           |
| --------------------------------- | ---- | ------------------------------------------------------------------------------------------------- |
| `make_clips`                      | 0    | Đọc `sources.csv`, cắt đoạn 4 giây thành 20 frame rộng 1280 px và tạo contact sheet               |
| `python scripts/check_dataset.py` | 0, 6 | Kiểm tra 10×20 frame, tên, chiều rộng, ảnh trùng, danh sách nguồn và độ phủ cảnh (QCD-25, QCD-27) |
| `prelabel_acceptance`             | 2    | Đếm nhãn giữ nguyên/sửa/xoá/bỏ sót theo track                                                     |
| `iaa_video`                       | 4, 6 | Tính F1, độ lệch polyline, kappa, ID switch và flicker                                            |
| `check_tracks`                    | 3, 6 | Tự động kiểm tra một phần lỗi QCV-21...QCV-24                                                     |
| `gold_compare`                    | 6    | So sánh nhãn annotator với team-gold và áp dụng quy tắc quyết định                                |

## Run the Dataset Validator

Chạy tại thư mục gốc repo:

```powershell
python scripts/check_dataset.py
```

Script chỉ dùng thư viện có sẵn của Python. Kết quả đạt xác nhận cấu trúc frame và các trường trong danh
sách nguồn; không xác minh giấy phép video hoặc chất lượng nhãn.

## Manual Frame Extraction

Ví dụ cắt từ video `v01.mp4`, bắt đầu tại `00:01:23`:

```powershell
New-Item -ItemType Directory -Force frames/c01 | Out-Null
ffmpeg -ss 00:01:23 -i raw/v01.mp4 -vf "fps=5,scale=1280:-2" -frames:v 20 -q:v 2 frames/c01/team_c01_%03d.jpg
```
