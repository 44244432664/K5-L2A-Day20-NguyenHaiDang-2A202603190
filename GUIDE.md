# Lab Workflow Guide

Tài liệu dành cho học viên và người hướng dẫn khi thực hiện Lab Ngày 20.

## Team Roles

| Role | Responsibility |
|---|---|
| Data Lead | Quản lý nguồn, frame, `sources.csv` và task CVAT |
| Annotator | Gán độc lập 2 clip overlap và các clip riêng |
| Reviewer | Kiểm chéo, chốt team-gold và thực hiện QC |
| Guideline Owner | Quản lý guideline v0/v1 và changelog |

Mỗi người giữ vai đã phân công ở Round 1. Sang Round 2, cả nhóm đổi vai.

## Overall Workflow

```text
Thu thập dữ liệu
-> Guideline v0
-> Pre-label
-> Gán nhãn độc lập Round 1
-> Đo đồng thuận v0
-> Xử lý ca khó (edge case)
-> Cập nhật guideline v1
-> Round 2 và team-gold
-> Kiểm tra chất lượng (QC 2)
-> Release / Hold / Rework
-> Trình bày và nộp bài
```

## Task 0 - Data Preparation

1. Gom video hợp lệ vào thư mục `raw/`.
2. Chọn 10 clip khác nhau.
3. Chọn một đoạn liên tục dài 4 giây cho mỗi clip.
4. Lấy 5 frame mỗi giây, tổng cộng 20 frame mỗi clip.
5. Xuất frame rộng 1280 px.
6. Điền `sources.csv` ở thư mục gốc.
7. Tạo contact sheet (ảnh tổng hợp các frame).
8. Tạo task trong CVAT.

Lệnh mẫu:

```powershell
ffmpeg -ss 00:01:23 -i raw/v01.mp4 `
  -vf "fps=5,scale=1280:-2" `
  -frames:v 20 -q:v 2 `
  frames/c01/team_c01_%03d.jpg
```

Kiểm tra số frame:

```powershell
(Get-ChildItem frames/c01 -File).Count
```

Kết quả phải là `20`.

## Task 1 - Guideline v0

Guideline v0 cần ghi:

- Các lớp đã chọn và thuộc tính bắt buộc.
- Quy tắc giữ hoặc đổi ID của track.
- Cách xử lý vật bị che khuất.
- Cách xác định điểm bắt đầu và kết thúc track.
- Quy tắc thay đổi thuộc tính theo thời gian.
- Vùng không gán nhãn.
- Các trường hợp chưa rõ.

Sau đó, mỗi annotator gán thử 3 frame.

## Task 2 - Pre-label Review

Chọn model, chạy trên ít nhất một clip và rà soát 10 track đầu tiên:

| Review Result | Meaning |
|---|---|
| `accept` | Nhãn đúng, không cần sửa |
| `edit` | Cần chỉnh hình vẽ hoặc thuộc tính |
| `delete` | Nhãn sai hoặc không cần thiết |
| `missed` | Model không phát hiện, người gán cần thêm |

Ghi kết quả vào `reports/prelabel_report.md`.

## Task 3 - Independent Annotation

- Không trao đổi khi gán 2 clip overlap.
- Dùng keyframe và nội suy giữa các frame.
- Giữ cùng một ID suốt track.
- Đánh dấu `occluded` khi vật bị che khuất.
- Không gán xe, người đi bộ, xe máy hoặc xe đạp.

## Task 4 - Agreement Measurement

Tính các chỉ số trên cùng 2 clip overlap:

- F1 theo lớp.
- Độ lệch polyline, đơn vị px.
- Cohen's kappa.
- Số lần ID switch.
- Tỷ lệ flicker.

Ghi kết quả v0 và v1 để so sánh.

## Task 5 - Edge Cases and Guideline v1

Phân loại bất đồng:

- A: một người gán sai.
- B: quy tắc chưa rõ.
- C: hình quá mờ hoặc khó quan sát.
- D: lỗi dữ liệu.

Gửi ít nhất 3 form đề xuất. Mỗi form cần nêu clip/frame, quy tắc hiện tại, quy tắc đề xuất và ảnh hưởng đến nhãn đã gán.

## Task 6 - Round 2 and QC

1. Đổi vai.
2. Gán lại theo guideline v1.
3. Chốt team-gold.
4. Tính lại IAA.
5. Kiểm tra ít nhất 60 nhãn.
6. Kiểm tra các mã QCD và đưa ra quyết định.

## Task 7 - Presentation

1. Dữ liệu và pre-label.
2. Quy trình và phân vai.
3. Đồng thuận v0 -> v1.
4. Ca khó tiêu biểu.
5. Quyết định và bài học.
