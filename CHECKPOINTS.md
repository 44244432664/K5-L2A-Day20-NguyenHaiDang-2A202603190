# Lab Checkpoints

## 09:30 - Kickoff

Nhóm cần:

- Phân công vai trò.
- Xác nhận mọi người truy cập được CVAT và thư mục Drive.
- Kiểm tra `ffmpeg`.
- Xác nhận nguồn video của từng thành viên.

**Kết quả cần có:** phân vai hoàn chỉnh và danh sách video ban đầu.

## 09:40 - Start Task 0

Nhóm cần:

- Gom 10 video.
- Loại video không đạt yêu cầu.
- Chọn 10 đoạn video dài 4 giây.
- Chọn 2 clip overlap.

## 10:05 - Data Checkpoint

Coach kiểm tra:

- Đủ 10 clip × 20 frame.
- Có đủ 4 loại cảnh bắt buộc.
- `sources.csv` có nguồn và giấy phép/đồng ý.
- Không có clip quay khi người quay đang lái xe.
- Frame rộng 1280 px, tên và thứ tự đúng.

Nhóm cần chuẩn bị trả lời:

- Đã loại clip nào?
- Vì sao loại clip đó?
- Đã chọn clip nào làm overlap?

Nếu bị trễ:

- Có từ 8 clip hợp lệ trở lên: tiếp tục với số clip đó và ghi vào biên bản quyết định.
- Có dưới 8 clip: nhận gói dữ liệu dự phòng, điểm thu thập dữ liệu tối đa 3/10.

Sau 10:05 không thu thập thêm clip.

## 10:20 - Guideline Checkpoint

Guideline v0 cần có:

- Danh sách 4-5 lớp nhãn.
- Vùng không gán.
- Quy tắc về track và thuộc tính.
- Danh sách các trường hợp chưa rõ.

## 10:35 - Start Round 1

Mỗi annotator bắt đầu gán nhãn độc lập.

Không trao đổi với nhau trong khi gán clip overlap.

Nếu Task 3 trễ hơn 5 phút:

- Giảm số clip riêng.
- Không bỏ Task 4.
- Không bỏ Task 5.
- Không bỏ clip overlap.

## 11:05 - Agreement Checkpoint v0

Nhóm cần có:

- F1 theo lớp.
- Độ lệch đường polyline.
- Cohen's kappa.
- Số lần ID switch.
- Tỷ lệ flicker.
- Ba vị trí có mức đồng thuận thấp nhất.

## 11:30 - Edge Case Checkpoint

Coach xem xét các form đề xuất. Mỗi form cần có:

- Bằng chứng clip/frame.
- Quy tắc hiện tại.
- Quy tắc đề xuất.
- Ảnh hưởng đến nhãn đã gán.

Trạng thái xử lý:

- `Approve`: đưa vào guideline v1.
- `Need info`: bổ sung bằng chứng/thông tin.
- `Reject`: không thêm vào guideline.

## 11:50 - Start Round 2

Nhóm đổi vai. Reviewer chốt team-gold từ các bản gán trên clip overlap.

## 12:10 - QC Checkpoint

Nhóm cần có:

- Mẫu kiểm ít nhất 60 nhãn.
- Mã lỗi được ghi đầy đủ.
- Kiểm tra các mã QCD-25 đến QCD-27.
- Biên bản quyết định gồm 5 dòng.
- Quyết định `Release`/`Hold`/`Rework`.

## 12:20 - Presentation Checkpoint

Bài trình bày 5 slide cần có:

- Dữ liệu và pre-label.
- Quy trình và phân vai.
- IAA v0/v1.
- Ca khó và form đề xuất.
- Quyết định và bài học.

## 12:50 - Submission

Nộp đầy đủ:

- Nhãn và file export CVAT.
- Guideline và changelog.
- Báo cáo IAA.
- Báo cáo pre-label.
- Danh sách ca khó.
- Phiếu QC 2.
- Biên bản quyết định.
- Slide trình bày.

Hoàn thành exit ticket và phần tổng kết cá nhân.
