# Mốc kiểm tra trong buổi

## 09:30 - Kickoff

Nhóm phải:

- Chia vai.
- Xác nhận mọi người truy cập được CVAT và thư mục Drive.
- Kiểm tra ffmpeg.
- Xác nhận nguồn video của từng người.

Kết quả: vai hoàn chỉnh và danh sách video ban đầu.

## 09:40 - Bắt đầu Task 0

Nhóm phải:

- Gom 10 video.
- Loại video không đạt.
- Chọn 10 đoạn 4 giây.
- Chọn 2 overlap clip.

## 10:05 - Checkpoint dữ liệu

Coach kiểm:

- Đủ 10 clip x 20 frame.
- Có đủ 4 loại cảnh bắt buộc.
- `sources.csv` có nguồn và giấy phép hoặc đồng ý.
- Không có clip quay khi người quay đang lái xe.
- Frame rộng 1280 px, đúng tên và thứ tự.

Nhóm chuẩn bị trả lời:

- Nhóm đã loại clip nào?
- Vì sao loại clip đó?
- Clip nào được chọn làm overlap?

Nếu trễ:

- Từ 8 clip hợp lệ trở lên: làm tiếp với 8 clip và ghi vào memo.
- Dưới 8 clip: nhận gói dữ liệu dự phòng, tối đa 3/10 điểm thu thập.

Sau 10:05 không thu thập thêm clip.

## 10:20 - Checkpoint guideline

Guideline v0 cần có:

- Danh sách 4-5 lớp.
- Vùng không gán.
- Quy tắc track và thuộc tính.
- Các ca chưa rõ.

## 10:35 - Bắt đầu Round 1

Mỗi annotator bắt đầu gán độc lập.

Không trao đổi với nhau khi gán overlap clip.

Nếu trễ quá 5 phút ở Task 3:

- Bớt clip riêng.
- Không bớt Task 4.
- Không bớt Task 5.
- Không bớt overlap clip.

## 11:05 - Checkpoint đồng thuận v0

Nhóm phải có:

- F1 theo lớp.
- Độ lệch đường vạch.
- Cohen's kappa.
- ID switch.
- Flicker.
- 3 chỗ đồng thuận thấp nhất.

## 11:30 - Checkpoint edge case

Coach duyệt form.

Mỗi form cần:

- Bằng chứng clip/frame.
- Quy tắc hiện tại.
- Quy tắc đề xuất.
- Ảnh hưởng đến nhãn đã gán.

Trạng thái:

- `Approve`: thêm vào guideline v1.
- `Need info`: bổ sung bằng chứng.
- `Reject`: không thêm vào guideline.

## 11:50 - Bắt đầu Round 2

Nhóm phải đổi vai.

Reviewer chốt team-gold từ các bản overlap.

## 12:10 - Checkpoint QC

Tối thiểu:

- Mẫu kiểm từ 60 nhãn.
- Ghi đầy đủ mã lỗi.
- Kiểm mã QCD-25 đến QCD-27.
- Có memo 5 dòng.
- Có quyết định Release/Hold/Rework.

## 12:20 - Checkpoint present

Slide 5 trang phải có:

- Dữ liệu/pre-label.
- Quy trình/phân vai.
- IAA v0/v1.
- Edge case/form.
- Quyết định/bài học.

## 12:50 - Nộp bài

Nộp đầy đủ:

- Nhãn và export CVAT.
- Guideline và changelog.
- IAA report.
- Pre-label report.
- Edge-case log.
- QC2 sheet.
- Decision memo.
- Slide.

Hoàn thành exit ticket và retro cá nhân.
