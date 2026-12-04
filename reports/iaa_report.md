# Inter-Annotator Agreement (IAA) Report

## Status

Chưa đo. Hiện repo chưa có bản export CVAT độc lập của các annotator hoặc file team-gold trong
`cvat_export/`. Không lấy số liệu từ XML pre-label để điền vào báo cáo. Chỉ đo sau khi các annotator
hoàn tất và export kết quả CVAT riêng.

Hai clip overlap: `c02` (giao lộ ướt mưa, có đèn giao thông) và `c07` (đường hẹp ban đêm, vạch mờ).
Annotator: Nguyễn Hải Đăng, Cao Quang Linh và Đặng Quốc Thái.

| Metric | v0 | v1 |
|---|---|---|
| F1 theo lớp (IoU ≥ 0,5) | Chờ bản export độc lập | Chờ bản gán theo guideline v1 |
| Độ lệch polyline (px, mục tiêu ≤ 5) | Chờ bản export độc lập | Chờ bản gán theo guideline v1 |
| Cohen's kappa (màu/kiểu/nhóm) | Chờ bản export độc lập | Chờ bản gán theo guideline v1 |
| Số lần ID switch | Chờ bản export độc lập | Chờ bản gán theo guideline v1 |
| Tỷ lệ flicker | Chờ bản export độc lập | Chờ bản gán theo guideline v1 |

## Three Lowest-Agreement Cases

Chờ đối chiếu các bản gán độc lập trên hai clip overlap.

## Disagreement Triage

Chờ bằng chứng từ kết quả đối chiếu:

- A: một annotator gán sai.
- B: quy tắc trong guideline chưa rõ.
- C: hình ảnh quá mờ hoặc khó quan sát.
- D: lỗi dữ liệu như chữ phủ trên hình, chói sáng, kính bẩn hoặc frame trùng.
