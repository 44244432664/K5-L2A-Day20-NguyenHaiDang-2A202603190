# Báo cáo đồng thuận video - HaiDang

Ngày đối chiếu kỹ thuật: 04/12/2026. Overlap: **c02** (giao lộ có đèn, đường ướt) và **c07** (đêm, vạch mờ). Chỉ số được tính từ các file XML; người review xác nhận nhãn và kết quả QC.

## Tình trạng dữ liệu

Đã lấy 14 export từ CVAT 2.84.0 và chỉnh local các bản annotator theo phản hồi drivable/biển thương mại. Các bảng sau tính lại trên XML đã sửa trong gói; server CVAT và bản snapshot gốc được giữ nguyên. Hai cặp ann1/ann2 của c02 và c07 có cùng hình học, ID và thuộc tính trên mọi frame. Bốn job còn ở annotation/new, cùng tài khoản Luma. Hai task gold có **0 track**. Chưa có snapshot Round 1 và Round 2 độc lập để tính IAA v0/v1 hoặc F1 so với team-gold. Không tạo bản annotator giả.

| Chỉ số bắt buộc | IAA v0 độc lập | IAA v1 độc lập |
|---|---|---|
| F1 từng lớp | Chưa có dữ liệu độc lập | Chưa có dữ liệu độc lập |
| Độ lệch polyline | Chưa có dữ liệu độc lập | Chưa có dữ liệu độc lập |
| Cohen's kappa | Chưa có dữ liệu độc lập | Chưa có dữ liệu độc lập |
| ID switch | Chưa có đối chiếu độc lập | Chưa có đối chiếu độc lập |
| Flicker thực tế | Chưa có xác nhận theo chuỗi ảnh | Chưa có xác nhận theo chuỗi ảnh |

## Đối chiếu kỹ thuật trên bản hiện có

Đây là **concordance của hai bản có cùng đầu vào và cùng đợt điều chỉnh**, không phải IAA độc lập hoặc độ chính xác. So hình học trên frame 1, 3, 5, 7, 9, 12, 14, 16, 18, 20, cùng danh sách cho hai clip.

| Clip | Lớp | TP | FP | FN | F1 hai bản hiện có |
|---|---|---:|---:|---:|---:|
| c02 | traffic_light | 60 | 0 | 0 | 1.000 |
| c02 | traffic_sign | 20 | 0 | 0 | 1.000 |
| c02 | drivable | 10 | 0 | 0 | 1.000 |
| c02 | lane | 0 | 0 | 0 | N/A: cả hai không có lane |
| c07 | traffic_light | 5 | 0 | 0 | 1.000 |
| c07 | traffic_sign | 0 | 0 | 0 | N/A: đã loại hai track biển thương mại |
| c07 | drivable | 10 | 0 | 0 | 1.000 |
| c07 | lane | 21 | 0 | 0 | 1.000 |

- Polyline c07: **0.00 px** sau làm tròn trên 21 cặp lane-frame. c02 không có lane nên N/A.
- Kappa traffic_light.color c02: **1.000**, n=60 cặp, vì hai bản giữ cùng màu đỏ/xanh.
- Kappa c02 sign_group: **không xác định**, n=20 đều unknown. Kappa c07 color, line_type, line_color không xác định do biên hằng; sign_group không có cặp nhãn để tính. Không thay N/A bằng 1.
- Số lần đổi B-ID đã ghép cho cùng A-ID: **0** mỗi clip. Đây là đối chiếu ID giữa bản sao, chưa kiểm ID so với vật thật.
- Trên cả 20 frame, từng bản annotator có **0 ứng viên A-B-A / 144 cửa sổ thuộc tính** ở c02, **0 / 77** ở c07. Tỷ lệ ứng viên 0%; chưa chứng minh không có flicker thật/sai màu. Mẫu số tính mọi thuộc tính đủ ba frame liên tiếp, kể cả thuộc tính bất biến.

### Phương pháp

Script: scripts/iaa_video.py. Ghép một-một theo lớp bằng Hungarian: box/polygon IoU ≥ 0.5; lane dùng khoảng cách đối xứng trung bình từ điểm lấy đều theo chiều dài tới đoạn polyline, ≤ 5 px. Lane là đường mở. F1 = 2TP/(2TP+FP+FN). Kappa chỉ dùng cặp đã ghép có thuộc tính, tính cả unknown và báo số cặp này. Mẫu số kappa bằng 0 trả N/A. TP là **nhãn-frame**, không phải vật độc lập.

Kết quả tính lại: personal/correction_review/concordance_c02_corrected.json và concordance_c07_corrected.json. Các JSON trong reports/evidence/concordance_c02.json và concordance_c07.json lưu phép đối chiếu trước sửa. Snapshot và hash export: reports/evidence/latest.json và thư mục mà manifest chỉ tới.

## Ba vị trí ghi nhận trước đợt sửa

Không thể xếp hạng “đồng thuận thấp nhất” từ bản sao. Đây là ưu tiên QC, chưa phải bất đồng giữa người.

1. c07 f11, track 4: biển cấm hình ô tô bị gán traffic_light. Loại A; sửa lớp và vòng đời.
2. c02 f11, track 8: biển thương mại bị gán traffic_sign, đã loại trong XML hiện tại. Loại A; CR-HaiDang-01.
3. c07 f11, track 2: polygon trước sửa bị co/giao chéo; đã thay hình học liền vùng trong XML hiện tại. Chờ kiểm lại; CR-HaiDang-03.

## Đo v0/v1 tiếp theo

Giữ snapshot hiện tại làm đầu vào, không đổi tên thành Round 1 đã hoàn thành. Mỗi annotator sửa riêng hai overlap và ghi ít nhất hai sửa đổi của mình; export, đóng băng Round 1. Sau coach duyệt CR, đổi vai, sửa Round 2 và export riêng. Reviewer xem chuỗi 20 frame rồi chốt gold. Chạy cùng script/frame/ngưỡng cho hai round, so từng annotator với gold rồi mới điền IAA v0/v1.
