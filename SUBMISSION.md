# Hướng dẫn bài nộp - Lab Ngày 20

Tài liệu này hướng dẫn chi tiết quy trình thực hiện và các mục cần nộp cho Lab Ngày 20.

## Thông tin nhóm

| Hạng mục            | Chi tiết                                                                          |
| :------------------ | :-------------------------------------------------------------------------------- |
| **Tên nhóm**        | HaiDang                                                                           |
| **Thành viên**      | Nguyễn Hải Đăng, Đặng Quốc Thái, Cao Quang Linh, Nguyễn Tuấn Hưng, Đặng Minh Quân |
| **Team lead**       | Nguyễn Hải Đăng _(kiêm annotator)_                                                |
| **Data lead**       | Cao Quang Linh _(kiêm annotator)_                                                 |
| **Annotators**      | Nguyễn Hải Đăng, Cao Quang Linh, Đặng Quốc Thái                                   |
| **Reviewer**        | Nguyễn Tuấn Hưng                                                                  |
| **Guideline owner** | Đặng Minh Quân                                                                    |
| **Trạng thái cuối** | Chưa đánh giá — cập nhật thành `Release`, `Hold` hoặc `Rework` sau QC             |

## Thời gian buổi lab

| Thời gian   | Công việc                        |
| ----------- | -------------------------------- |
| 09:30-09:40 | Kickoff, chia vai                |
| 09:40-10:05 | Thu thập, cắt và tạo task CVAT   |
| 10:05-10:20 | Viết guideline v0                |
| 10:20-10:35 | Đánh giá pre-label               |
| 10:35-11:05 | Round 1: gán nhãn độc lập        |
| 11:05-11:20 | Đo đồng thuận v0                 |
| 11:20-11:30 | Nghỉ                             |
| 11:30-11:50 | Xử lý edge case và sửa guideline |
| 11:50-12:10 | Round 2, QC 2 và quyết định      |
| 12:10-12:20 | Chuẩn bị 5 slide                 |
| 12:20-12:50 | Present                          |
| 12:50-13:00 | Nộp bài và exit ticket           |

## 1. Chuẩn bị trước buổi

1. Mỗi thành viên mang ít nhất 2 video hợp lệ hoặc 2 link video Creative Commons.
2. Ghi rõ nguồn, chủ sở hữu hoặc người quay, ngày, địa điểm và giấy phép.
3. Cài `ffmpeg`, đăng nhập CVAT và truy cập Google Sheet/Google Form của lớp.
4. Tạo vai: Data lead, Annotator 1-3, Reviewer và Guideline owner.

Không quay hoặc sử dụng video khi người quay đang lái xe.

## 2. Task 0 - Thu thập và chuẩn hoá dữ liệu

1. Đặt video gốc vào `raw/`.
2. Đặt tên video là `v01.mp4`, `v02.mp4`, ..., `v10.mp4`.
3. Chỉ chọn 10 video khác nhau. Mỗi video chỉ lấy một đoạn dài 4 giây.
4. Chọn 2 overlap clip khó nhất:
   - Ít nhất 1 giao lộ có đèn.
   - Ít nhất 1 đoạn vạch mờ hoặc bị xe máy che.
5. Cắt đúng 20 frame cho mỗi clip.

```powershell
mkdir -p frames/c01

ffmpeg -ss 00:01:23 -i raw/v01.mp4 `
  -vf "fps=5,scale=1280:-2" `
  -frames:v 20 -q:v 2 `
  frames/c01/teamA_c01_%03d.jpg

(Get-ChildItem frames/c01 -File).Count
```

Kết quả kiểm tra phải là `20`.

6. Điền `data/sources.csv` cho từng clip:
   - `clip_id`, `video_file`
   - `source_type`
   - `url_or_owner`
   - `licence_or_consent`
   - `recorded_date`, `location`
   - `start_time`
   - `scene`, `conditions`
   - `overlap`
   - `note`
7. Tạo contact sheet.
8. Tạo task CVAT cho 10 clip.
9. Với mỗi overlap clip, tạo một task riêng cho từng annotator.

Coach kiểm lúc 10:05. Sau mốc này không thu thập thêm clip.

## 3. Task 1 - Viết guideline v0

1. Xem contact sheet của 10 clip.
2. Chọn 4-5 lớp chính trong Guideline Road v2.0.
3. Ghi rõ vì sao chọn từng lớp.
4. Viết guideline v0 một trang gồm:
   - Lớp và thuộc tính bắt buộc.
   - Quy tắc giữ ID và vòng đời track.
   - Quy tắc xử lý vật che khuất.
   - Quy tắc thay đổi thuộc tính theo thời gian.
   - Vùng không gán.
   - Các ca chưa rõ.
5. Mỗi annotator gán thử 3 frame khác nhau.
6. Lưu tại `guideline/guideline_v0.md`.

## 4. Task 2 - Chạy và đánh giá pre-label

1. Chọn model pre-label.
2. Chạy model trên ít nhất 1 clip.
3. Nếu model không chạy được, ghi rõ đã dùng pre-label dự phòng.
4. Xem các track và phân loại:
   - `accept`: giữ nguyên.
   - `edit`: sửa hình vẽ hoặc thuộc tính.
   - `delete`: xoá nhãn sai.
   - `missed`: model bỏ sót.
5. Ghi kết quả vào `reports/prelabel_report.md`.

Mục tiêu phải có model, số giữ/sửa/xoá/bỏ sót và 3 chỗ model bỏ sót.

## 5. Task 3 - Gán nhãn độc lập

1. Mỗi annotator làm việc độc lập trên 2 overlap clip và clip riêng.
2. Không trao đổi khi gán overlap clip.
3. Dùng keyframe và nội suy thay vì vẽ từng frame.
4. Giữ cùng một ID suốt track.
5. Chỉ đổi thuộc tính khi thực tế thay đổi.
6. Đánh dấu `occluded` khi bị che.

Export CVAT for video 1.1 theo tên:

```text
cvat_export/overlap/team_clip_annotator.xml
cvat_export/individual/team_clip_annotator.xml
```

## 6. Task 4 - Đo đồng thuận v0

Chạy script hoặc tính tay trên 10 frame cách đều.

Ghi vào `reports/iaa_report.md`:

- F1 theo từng lớp.
- Độ lệch đường vạch bằng px.
- Cohen's kappa.
- Số ID switch.
- Số flicker.

Chọn 3 chỗ đồng thuận thấp nhất để xử lý ở Task 5.

## 7. Task 5 - Xử lý edge case và sửa guideline

Phân loại mỗi bất đồng:

- `A`: một người gán sai.
- `B`: quy tắc chưa rõ.
- `C`: hình quá khó hoặc mờ.
- `D`: lỗi dữ liệu.

Thực hiện:

1. Ghi ít nhất 5 edge case vào `data/edge_cases.csv`.
2. Mỗi ca ghi clip, frame, mô tả, cách gán của từng người và loại A-D.
3. Gửi ít nhất 3 form đề xuất sửa guideline vào `forms/`.
4. Mỗi form cần có bằng chứng, quy tắc hiện tại, quy tắc đề xuất và mã `CR-team-number`.
5. Chờ coach duyệt: `Approve`, `Reject` hoặc `Need info`.
6. Cập nhật `guideline/guideline_v1.md`.
7. Mỗi thay đổi trong `guideline/changelog.md` phải ghi mã form.

Không sửa guideline bằng trao đổi miệng.

## 8. Task 6 - Round 2, QC 2 và quyết định

1. Đổi vai: Annotator ↔ Reviewer ↔ Guideline owner.
2. Mỗi người sửa track theo guideline v1.
3. Reviewer chốt team-gold cho 2 overlap clip.
4. Đo lại IAA v1 trên cùng 2 overlap clip.
5. Kiểm ít nhất 60 nhãn bằng Phiếu QC 2.
6. Kiểm dữ liệu QCD-25 đến QCD-27.
7. So bản annotator với team-gold.
8. Viết memo 5 dòng vào `reports/decision.md`.

Quy tắc quyết định:

| Điều kiện                                | Quyết định |
| ---------------------------------------- | ---------- |
| Có lỗi nặng                              | Rework     |
| Thiếu nguồn                              | Hold       |
| Lỗi chính vượt 5%                        | Rework     |
| Còn ca chờ coach duyệt                   | Hold       |
| Không có lỗi nặng hoặc chính vượt ngưỡng | Release    |

## 9. Task 7 - Chuẩn bị present

Slide gồm 5 trang:

1. Dữ liệu và pre-label.
2. Quy trình và phân vai.
3. Đồng thuận v0 -> v1.
4. 2 edge case tiêu biểu và kết quả form.
5. Quyết định và bài học.

Làm mờ biển số, khuôn mặt và che GPS trên mọi ảnh.

## 10. Danh sách sản phẩm nộp

- `data/sources.csv`
- `contact_sheet.jpg`
- `frames/` đúng 10 clip x 20 frame
- `guideline/guideline_v0.md`
- `guideline/guideline_v1.md`
- `guideline/changelog.md`
- `cvat_export/overlap/`
- `cvat_export/individual/`
- `reports/iaa_report.md`
- `reports/prelabel_report.md`
- `data/edge_cases.csv`
- `forms/`
- `reports/qc2_sheet.csv`
- `reports/decision.md`
- `presentation/present.pdf`

Không nộp video gốc qua email.
