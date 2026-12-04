# Lab Ngày 20 - Xưởng nhãn video Road/SVM

Repository của bài thực hành **AI20K · AI in Action · VinUni**:
thu thập 10 clip giao thông Việt Nam, chuẩn hoá 200 frame, gán nhãn video,
đo mức đồng thuận, xử lý edge case, kiểm tra chất lượng và quyết định
`Release / Hold / Rework`.

## Kết quả kiểm hiện tại - 04/12/2026

Theo yêu cầu cập nhật của coach, chỉ gửi [báo cáo lab](reports/lab_report.md).
Các file report, form, CSV, PDF và XML cần cho gói Drive được lưu trên GitHub; toàn bộ ảnh, video, script, log và bản sao lưu giữ local. `to_drive.zip` giữ local vì có chứa 200 frame chưa làm mờ. Hướng xử lý đề xuất là **Rework**:
phiếu hỗ trợ rà soát có 13 mục được gợi ý mức nặng và 44 mục mức chính trên 60 nhãn-frame; người review cần xác nhận trước khi chốt QC.
Hai cặp overlap hiện còn là bản sao cùng prelabel; chưa có hai round độc lập,
team-gold hoặc quyết định coach. Các báo cáo không thay các bước này bằng số liệu giả.

Báo cáo chuyên mục: [prelabel](reports/prelabel_report.md), [đồng thuận](reports/iaa_report.md), [memo](reports/decision.md).
Ba form đề xuất: [CR-HaiDang-01](forms/CR-HaiDang-01.md), [CR-HaiDang-02](forms/CR-HaiDang-02.md), [CR-HaiDang-03](forms/CR-HaiDang-03.md).

## Tài liệu lab

| Tài liệu                         | Mục đích                                    |
| -------------------------------- | ------------------------------------------- |
| [SUBMISSION.md](SUBMISSION.md)   | Quy trình làm bài và danh sách sản phẩm nộp |
| [GUIDE.md](GUIDE.md)             | Hướng dẫn thao tác từng Task                |
| [RULES.md](RULES.md)             | Quy tắc dữ liệu, nhãn, privacy và guideline |
| [RUBRIC.md](RUBRIC.md)           | Tiêu chí chấm điểm                          |
| [CHECKPOINTS.md](CHECKPOINTS.md) | Mốc kiểm tra và xử lý trễ giờ               |

## Cấu trúc làm việc local

Bảng dưới mô tả tài liệu và dữ liệu làm bài; file gửi coach chỉ là `reports/lab_report.md`.

| Path                          | Nội dung                                                                | Task |
| ----------------------------- | ----------------------------------------------------------------------- | ---- |
| `raw/`                        | Video nguồn `v01.mp4` ... `v10.mp4`; không commit, giữ trong team Drive | 0    |
| `frames/c01` ... `frames/c10` | 10 clip × 20 JPG, rộng 1280 px                                          | 0    |
| `sources.csv`                 | Nguồn, giấy phép/dồng ý, thời điểm bắt đầu, scene và overlap            | 0    |
| `contact_sheet.jpg`           | Contact sheet của toàn bộ clip                                          | 0    |
| `guideline/`                  | Guideline v0, guideline v1, changelog có mã CR                          | 1, 5 |
| `reports/prelabel_report.md`  | Model và số keep/edit/delete/missed                                     | 2    |
| `cvat_export/overlap/`        | 2 overlap clip: export từng annotator và team-gold                      | 3, 6 |
| `cvat_export/individual/`     | Export nhãn của clip riêng                                              | 3    |
| `reports/iaa_report.md`       | F1, độ lệch polyline, kappa, ID switch, flicker v0/v1                   | 4, 6 |
| `edge_cases.csv`              | Tối thiểu 5 edge case, phân loại A-D                                    | 5    |
| `forms/`                      | Tối thiểu 3 đề xuất sửa guideline với mã CR                             | 5    |
| `qa/`                         | QC2 sheet, mã lỗi và memo quyết định                                    | 6    |
| `scripts/`                    | Script hỗ trợ Task 0-6                                                  | 0-6  |

## Quy tắc tên file

- Export CVAT: `team_cNN_annN.xml`, ví dụ `teamA_c01_ann1.xml`.
- Team-gold: `teamA_c01_gold.xml`.
- Clip: `c01` ... `c10`.
- Frame: `teamA_c01_001.jpg` ... `teamA_c01_020.jpg`.

## Quy trình ngắn

1. Thu thập và chuẩn hoá dữ liệu.
2. Viết guideline v0.
3. Chạy và đánh giá pre-label.
4. Gán nhãn độc lập ở Round 1.
5. Đo đồng thuận v0.
6. Xử lý edge case và gửi form sửa guideline.
7. Cập nhật guideline v1.
8. Gán lại ở Round 2 và chốt team-gold.
9. Kiểm tra QC 2 và ghi memo quyết định.
10. Gửi báo cáo theo yêu cầu cập nhật của coach.

Chi tiết xem [SUBMISSION.md](SUBMISSION.md) và [GUIDE.md](GUIDE.md).

## Quy tắc quan trọng

- Chỉ gán phần tử đường theo Guideline Road v2.0.
- Không gán xe hoặc người đi bộ.
- Không gán thiếu nguồn hoặc clip không có giấy phép/dồng ý.
- Không commit hoặc gửi video gốc qua email.
- Không sửa guideline bằng lời nói; mọi thay đổi đi qua form.
- Làm mờ biển số, khuôn mặt và che tọa độ GPS trước khi chia sẻ ảnh.

Xem [RULES.md](RULES.md), [RUBRIC.md](RUBRIC.md) và
[CHECKPOINTS.md](CHECKPOINTS.md) để biết quy tắc, điểm số và mốc kiểm tra.
