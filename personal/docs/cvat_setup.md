# CVAT Setup Guide - Day 20

Chạy các lệnh từ thư mục gốc repo. Script tạo một project và các task riêng theo phân công, bao gồm
task gold riêng cho từng clip overlap. Script không nhập pre-label và không tự rà soát chất lượng nhãn.

## Preparation

1. Cài thư viện vào môi trường ảo của project:

   ```powershell
   .venv\Scripts\python.exe -m pip install -r personal\src\requirements.txt
   ```

   CVAT SDK được ghim ở phiên bản 2.84.0. Kiểm tra phiên bản server thực tế và điều chỉnh nếu cần;
   phiên bản server chưa được xác minh trong lần ghi tài liệu này.

2. Sao chép `personal/src/.env.example` thành `.env` ở thư mục gốc. Điền `TEAM`, `CVAT_HOST` và một
   trong hai cách xác thực: `CVAT_USER` kèm `CVAT_PASSWORD`, hoặc `CVAT_TOKEN` (personal access token
   của CVAT). Chỉ điền `CVAT_ORG` khi dùng organization. Git đã bỏ qua `.env`; không commit thông tin
   đăng nhập.
3. Nhóm thống nhất 4 lớp và thuộc tính. `personal/src/labels.json` khớp với guideline hiện tại tại
   `guideline/guideline_v0.md`. Một bản nháp khác được giữ ở `guideline/guideline_v0_remote_draft.md`;
   cần thống nhất lớp, giá trị thuộc tính và quy tắc theo dõi trước khi cấu hình.
4. Trong `sources.csv`, xác nhận đúng 2 clip overlap và đặt `overlap` là `yes` hoặc `no` cho tất cả clip.
   Điền nguồn và giấy phép/đồng ý.
5. Điền `personal/src/assignments.csv` với các cột `clip_id,annotator,cvat_user`.
   Clip thường có một dòng `annN`. Mỗi clip overlap cần ít nhất hai annotator/CVAT user khác nhau và
   một dòng `gold` kèm người phụ trách. Với hai annotator cho mỗi clip overlap, tổng cộng cần 14 dòng.
   Các CVAT user phải tồn tại và tài khoản đang đăng nhập phải nhìn thấy họ.
6. Đảm bảo mỗi `frames/cNN/` có đúng `team_cNN_001.jpg` đến `team_cNN_020.jpg`, rộng 1280 px.
   Bộ kiểm tra cũng phát hiện ảnh trùng byte giữa các clip, frame thiếu hoặc sai tên.

## Run Setup

```powershell
.venv\Scripts\python.exe personal\src\cvat_setup.py --dry-run
.venv\Scripts\python.exe personal\src\cvat_setup.py
.venv\Scripts\python.exe personal\src\cvat_setup.py --update-labels
```

`--team` và `--host` ghi đè giá trị môi trường. `--only c01,c02` giới hạn task được tạo, nhưng bước
kiểm tra vẫn xác nhận toàn bộ nguồn và phân công. `--repo-root` chọn thư mục dữ liệu repo khác. Chạy
`--dry-run` chỉ kiểm tra dữ liệu cục bộ và liệt kê task dự kiến, không kết nối hoặc ghi dữ liệu vào CVAT.
Chế độ này không so sánh được nhãn của project đã tồn tại.

Khi dùng máy chủ bên ngoài, phải làm mờ khuôn mặt/biển số và che GPS trước khi tải ảnh, sau đó truyền
`--frames-blurred`. Đây chỉ là xác nhận của người chạy, không phải kiểm tra quyền riêng tư tự động.
Máy localhost, loopback và địa chỉ RFC 1918/IPv6 ULA không cần xác nhận này; hostname khác cần có cờ.

Script tìm project/task theo tên trước khi tạo. Task cũ chỉ được bỏ qua nếu có 20 frame, một job và đúng
người được giao cho cả task lẫn job; trường hợp không khớp cần kiểm tra thủ công. Nếu tải lên lỗi, CVAT
có thể còn task chưa hoàn chỉnh: hãy kiểm tra trước khi chạy lại. Script in đường dẫn job và ghi
`personal/src/task_map.csv` (Git bỏ qua file này). Chạy một phần sẽ giữ các dòng cũ trong bản đồ; tự
xoá dòng lỗi thời sau khi đổi project/server. Export nhãn theo định dạng CVAT for video 1.1.

`--update-labels` chỉ đề nghị bổ sung lớp, thuộc tính và giá trị thuộc tính. Script cảnh báo nếu có mục bị
đổi hoặc xoá nhưng không tự xoá chúng. Tự rà soát việc đổi tên/xoá và ghi change request vào changelog.
Thử cập nhật schema trên project riêng trước khi áp dụng lên dữ liệu đã gán nhãn.

## Verification and Current Status

Kiểm tra tổng hợp cục bộ đã đạt với 10 clip và 14 phân công, gồm cả tình huống thiếu frame và kiểm tra
máy chủ nội bộ/bên ngoài. Frame hiện có đạt kiểm tra chiều rộng, tên và ảnh trùng. `sources.csv` chọn
`c02`, `c07` làm overlap; `personal/src/assignments.csv` hiện có 14 dòng phân công.

Project CVAT cục bộ chưa được xác minh trong phiên kiểm tra hiện tại. Trước khi dùng, xác nhận máy chủ
đang hoạt động; tạo/chạy cấu hình với `--dry-run`; rồi kiểm tra frame đầu/cuối, lớp, người được giao,
hành vi chạy lại và việc bổ sung lớp trên một project thử nghiệm. Không xem các thông tin trạng thái
được ghi dưới đây là bằng chứng máy chủ vẫn đang chạy.

## Previously Recorded Local CVAT Instance (2026-12-04)

- CVAT 2.84.0 được cài bằng Docker tại `C:\Users\PC\cvat`, địa chỉ `http://localhost:8080`.
- Tài khoản script là `admin`; mật khẩu chỉ lưu trong `.env` đã bị Git bỏ qua. Các task được giao cho `Luma`.
- Project `teamA_road_day20` (ID 5), gồm 14 task (ID 26-39); overlap là c02 và c07.
- Khi `ann1`/`ann2` dùng chung một tài khoản, chạy với `--allow-shared-user`.

## Generate Pre-labels with SAM2.1

```powershell
# Tạo môi trường GPU riêng một lần
python -m venv personal\.venv-prelabel
personal\.venv-prelabel\Scripts\python.exe -m pip install -r personal\src\requirements-prelabel.txt --extra-index-url https://download.pytorch.org/whl/cu128

# Tạo XML cho các clip, cùng preview và summary
personal\.venv-prelabel\Scripts\python.exe personal\src\sam2_prelabel.py

# Nhập vào task annN; task đã có nhãn sẽ được bỏ qua (dùng --force để thay thế)
.venv\Scripts\python.exe personal\src\cvat_import_prelabel.py
```

Pipeline và các điểm yếu đã biết được ghi trong `reports/prelabel_report.md`.
