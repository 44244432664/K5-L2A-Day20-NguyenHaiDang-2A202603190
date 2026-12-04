# Day 20 Lab - Road/SVM Video Annotation Workshop

Repository của bài thực hành **AI20K · AI in Action · VinUni**:
thu thập 10 clip giao thông Việt Nam, chuẩn hoá 200 frame, gán nhãn video,
đo mức đồng thuận, xử lý edge case, kiểm tra chất lượng và quyết định
`Release / Hold / Rework`.

## Lab Documents

| Document                         | Purpose                                            |
| -------------------------------- | -------------------------------------------------- |
| [SUBMISSION.md](SUBMISSION.md)   | Quy trình làm bài và danh sách sản phẩm nộp        |
| [GUIDE.md](GUIDE.md)             | Hướng dẫn thao tác từng Task                       |
| [RULES.md](RULES.md)             | Quy tắc dữ liệu, nhãn, quyền riêng tư và guideline |
| [RUBRIC.md](RUBRIC.md)           | Tiêu chí chấm điểm                                 |
| [CHECKPOINTS.md](CHECKPOINTS.md) | Mốc kiểm tra và xử lý trễ giờ                      |

## Submission Structure

| Path                          | Description                                                             | Task |
| ----------------------------- | ----------------------------------------------------------------------- | ---: |
| `raw/`                        | Video nguồn `v01.mp4` ... `v10.mp4`; không commit, giữ trong Drive nhóm |    0 |
| `frames/c01` ... `frames/c10` | 10 clip × 20 ảnh JPG, rộng 1280 px                                      |    0 |
| `sources.csv`                 | Nguồn, giấy phép/đồng ý, thời điểm bắt đầu, loại cảnh và overlap        |    0 |
| `contact_sheet.jpg`           | Ảnh tổng hợp các frame của toàn bộ clip                                 |    0 |
| `guideline/`                  | Guideline v0, guideline v1, nhật ký thay đổi có mã CR                   | 1, 5 |
| `reports/prelabel_report.md`  | Model và số nhãn giữ/sửa/xoá/bỏ sót                                     |    2 |
| `reports/dataset_audit.md`    | Kiểm tra cấu trúc frame và các mục dữ liệu cần xác minh                 | 0, 6 |
| `cvat_export/overlap/`        | 2 clip overlap: export từng người gán nhãn và team-gold                 | 3, 6 |
| `cvat_export/individual/`     | Export nhãn của clip riêng                                              |    3 |
| `reports/iaa_report.md`       | F1, độ lệch polyline, kappa, ID switch và flicker v0/v1                 | 4, 6 |
| `edge_cases.csv`              | Tối thiểu 5 ca khó, phân loại A-D                                       |    5 |
| `forms/`                      | Tối thiểu 3 đề xuất sửa guideline, có mã CR                             |    5 |
| `qa/`                         | Phiếu QC 2, mã lỗi và biên bản quyết định                               |    6 |
| `scripts/`                    | Script hỗ trợ Task 0-6                                                  |  0-6 |

## File Naming

- Export CVAT: `team_cNN_annN.xml`, ví dụ `teamA_c01_ann1.xml`.
- Team-gold: `teamA_c01_gold.xml`.
- Clip: `c01` ... `c10`.
- Frame: `team_c01_001.jpg` ... `team_c01_020.jpg` (theo bộ dữ liệu hiện có).

## Quick Workflow

1. Thu thập và chuẩn hoá dữ liệu.
2. Viết guideline v0.
3. Chạy và đánh giá pre-label.
4. Gán nhãn độc lập ở Round 1.
5. Đo đồng thuận v0.
6. Xử lý edge case và gửi form sửa guideline.
7. Cập nhật guideline v1.
8. Gán lại ở Round 2 và chốt team-gold.
9. Kiểm tra QC 2 và ghi memo quyết định.
10. Trình bày 5 slide và nộp bài.

Chi tiết xem [SUBMISSION.md](SUBMISSION.md) và [GUIDE.md](GUIDE.md).

## Important Rules

- Chỉ gán phần tử đường theo Guideline Road v2.0.
- Không gán xe hoặc người đi bộ.
- Không gán thiếu nguồn hoặc clip không có giấy phép/đồng ý.
- Không commit hoặc gửi video gốc qua email.
- Không sửa guideline bằng lời nói; mọi thay đổi đi qua form.
- Làm mờ biển số, khuôn mặt và che tọa độ GPS trước khi chia sẻ ảnh.

Xem [RULES.md](RULES.md), [RUBRIC.md](RUBRIC.md), [CHECKPOINTS.md](CHECKPOINTS.md) và
[qa/README.md](qa/README.md) để biết quy tắc, cách chấm điểm, mốc kiểm tra và cách điền phiếu QC.
