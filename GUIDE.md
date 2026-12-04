# Hướng dẫn vận hành buổi lab

Tài liệu dành cho học viên và coach khi thực hiện Lab Ngày 20.

## Phân vai

| Vai | Trách nhiệm |
|---|---|
| Data lead | Quản lý nguồn, frame, `sources.csv` và task CVAT |
| Annotator | Gán độc lập 2 overlap clip và clip riêng |
| Reviewer | Kiểm chéo, chốt team-gold và thực hiện QC |
| Guideline owner | Quản lý guideline v0/v1 và changelog |

Mỗi người chỉ giữ vai ở Round 1. Ở Round 2, toàn nhóm đổi vai.

## Quy trình tổng quát

```text
Thu thập dữ liệu
-> Guideline v0
-> Pre-label
-> Gán độc lập Round 1
-> Đo đồng thuận v0
-> Xử lý edge case
-> Cập nhật guideline v1
-> Round 2 và team-gold
-> QC 2
-> Release / Hold / Rework
-> Present và nộp bài
```

## Task 0 - Chuẩn hoá dữ liệu

1. Gom video hợp lệ vào thư mục `raw/`.
2. Chọn 10 clip khác nhau.
3. Chọn 1 đoạn 4 giây cho mỗi clip.
4. Lấy 5 frame mỗi giây, tổng 20 frame mỗi clip.
5. Xuất frame rộng 1280 px.
6. Điền `data/sources.csv`.
7. Tạo contact sheet.
8. Tạo task CVAT.

Lệnh mẫu:

```powershell
ffmpeg -ss 00:01:23 -i raw/v01.mp4 `
  -vf "fps=5,scale=1280:-2" `
  -frames:v 20 -q:v 2 `
  frames/c01/teamA_c01_%03d.jpg
```

Kiểm tra:

```powershell
(Get-ChildItem frames/c01 -File).Count
```

Kết quả phải là `20`.

## Task 1 - Guideline v0

Guideline v0 phải ghi:

- Các lớp đã chọn và thuộc tính bắt buộc.
- Quy tắc giữ hoặc đổi track ID.
- Cách xử lý vật che khuất.
- Cách xử lý khi bắt đầu và kết thúc track.
- Quy tắc đổi thuộc tính theo thời gian.
- Vùng không gán.
- Các ca chưa rõ.

Sau đó, mỗi annotator gán thử 3 frame.

## Task 2 - Pre-label

Chọn model, chạy trên ít nhất 1 clip và phân loại 10 track đầu tiên:

| Loại | Ý nghĩa |
|---|---|
| Accept | Giữ nguyên |
| Edit | Sửa hình vẽ hoặc thuộc tính |
| Delete | Xoá nhãn sai |
| Missed | Model bỏ sót |

Ghi kết quả vào `reports/prelabel_report.md`.

## Task 3 - Gán độc lập

- Không trao đổi trong khi gán 2 overlap clip.
- Dùng keyframe và nội suy.
- Giữ cùng một ID suốt track.
- Đánh dấu `occluded` khi vật bị che.
- Không gán xe, người đi bộ, xe máy và xe đạp.

## Task 4 - Đo đồng thuận

Tính các chỉ số trên cùng 2 overlap clip:

- F1 theo lớp.
- Độ lệch polyline bằng px.
- Cohen's kappa.
- ID switch.
- Flicker.

Ghi v0 và v1 để so sánh.

## Task 5 - Edge case và guideline v1

Phân loại bất đồng:

- A: một người gán sai.
- B: quy tắc chưa rõ.
- C: hình quá mờ hoặc khó.
- D: lỗi dữ liệu.

Gửi ít nhất 3 form đề xuất. Mỗi form cần clip/frame, quy tắc hiện tại, quy tắc đề xuất và ảnh hưởng đến nhãn đã gán.

## Task 6 - Round 2 và QC

1. Đổi vai.
2. Gán lại theo guideline v1.
3. Chốt team-gold.
4. Tính lại IAA.
5. Kiểm ít nhất 60 nhãn.
6. Kiểm đủ mã QCD và quyết định.

## Task 7 - Present

1. Dữ liệu và pre-label.
2. Quy trình và phân vai.
3. Đồng thuận v0 -> v1.
4. Edge case tiêu biểu.
5. Quyết định và bài học.
