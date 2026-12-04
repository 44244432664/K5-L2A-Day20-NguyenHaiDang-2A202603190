# Hướng dẫn gán nhãn v0

> **Trạng thái bản nháp:** Nội dung dùng bộ nhãn CVAT hiện tại. Nhóm cần thống nhất các quy tắc trước khi bắt đầu gán nhãn.

Phạm vi gán nhãn là các phần tử đường theo Guideline Road v2.0. Xe và người xuất hiện trong cảnh được xem là vật che khuất. Khi chúng che phần tử đường, đánh dấu phần tử đó bằng thuộc tính `occluded`. Cấu hình CVAT nằm tại [scripts/cvat/labels.json](../scripts/cvat/labels.json).

## Bốn lớp chính và lý do lựa chọn

| Lớp | Hình học | Thuộc tính bắt buộc | Lý do |
|---|---|---|---|
| `traffic_light` — đèn giao thông | Hộp chữ nhật | `color` gồm `red` (đỏ), `yellow` (vàng), `green` (xanh), `off` (tắt), `unknown` (chưa xác định). Thuộc tính thay đổi theo thời gian. | Bộ dữ liệu cần ít nhất 2 clip giao lộ có đèn. Màu đèn giúp kiểm tra lỗi nhấp nháy thuộc tính. YOLO-COCO phát hiện đèn nhưng chưa xác định màu. |
| `traffic_sign` — biển báo | Hộp chữ nhật | `sign_group` gồm `prohibitory` (cấm), `warning` (cảnh báo), `mandatory` (hiệu lệnh), `informational` (chỉ dẫn), `auxiliary` (biển phụ), `unknown` (chưa xác định). | Bộ dữ liệu cần ít nhất 2 clip nhiều biển báo. Cảnh Việt Nam có biển cũ và mới. YOLO-COCO chỉ có lớp biển STOP, giúp nhóm đo phần mô hình bỏ sót. |
| `drivable` — vùng xe chạy được | Đa giác | Chưa thêm thuộc tính. | Dùng cho hẻm, đường vạch mờ hoặc thiếu vạch, nơi khó xác định hình dạng đường bằng lớp `lane`. |
| `lane` — vạch làn | Đường gấp khúc (polyline) | `line_type` gồm `solid` (liền), `dashed` (đứt), `double_solid` (đôi liền), `solid_dashed` (liền–đứt), `unknown`. `line_color` gồm `white` (trắng), `yellow` (vàng), `unknown`. | Bộ dữ liệu cần ít nhất 2 clip vạch rõ. Xe máy che vạch là tình huống dễ gây đổi ID. Có thể dùng YOLOP hoặc UFLD để tạo nhãn ban đầu. |

Các lớp `road_curb`, `crosswalk`, `stop_line`, `road_arrow`, `road_text` nằm ngoài phạm vi v0 vì xuất hiện ít hơn trong từng clip và vùng `drivable` đã mô tả phần lớn ranh giới mặt đường. Việc bổ sung lớp ở v1 cần thông qua form đề xuất thay đổi (CR).

## Quy tắc vẽ từng lớp

- **Đèn và biển báo** — Vẽ hộp ôm sát vỏ đèn hoặc mặt biển, gồm viền và loại trừ cột đỡ. Chỉ gán đối tượng hướng về phía xe quan sát, có cạnh ngắn ít nhất **12 px**. Vẽ hộp đèn tách khỏi màn hình đếm ngược. Biển phụ bên dưới có hộp riêng, đặt `sign_group=auxiliary`.
- **Vạch làn** — Mỗi vạch sơn có một polyline, đặt điểm từ phía dưới ảnh lên trên đến nơi còn phân biệt được vạch. Vạch đứt dùng một polyline nối qua các khoảng trống. Vạch đôi dùng một polyline theo đường giữa, với `double_solid` hoặc `solid_dashed`.
- **Vùng xe chạy được** — Vẽ một đa giác cho bề mặt đường đã trải mà ô tô được phép đi, gồm cả hai chiều và bị giới hạn bởi bó vỉa, rào chắn hoặc dải phân cách. Loại trừ vỉa hè. Bao gồm mặt đường nằm dưới các xe, giữ đa giác liền vùng.
- Chọn `unknown` khi thực sự chưa đọc được giá trị do đối tượng quá nhỏ, mờ hoặc ngược sáng. Kiểm tra hình ảnh trước khi chọn.

## Năm quy tắc quan trọng cho video

1. **Giữ ID ổn định.** Mỗi đối tượng thật có một track xuyên suốt clip. Mỗi ID chỉ thuộc về một đối tượng, mỗi vạch có track riêng.
2. **Xử lý che khuất.** Khi xe hoặc người che ít nhất **20%** đối tượng, đặt `occluded` tại các frame bị che và giữ track. Nếu đối tượng bị che hoàn toàn trong tối đa **5 frame (1 giây)** rồi xuất hiện lại ở vị trí dự kiến, giữ ID cũ và đánh dấu `outside` ở các frame bị che hoàn toàn. Khi bị che quá 5 frame hoặc chưa chắc là cùng đối tượng, tạo track mới và ghi một dòng vào `edge_cases.csv`.
3. **Kết thúc track.** Đặt `outside` tại frame đầu tiên đối tượng ra khỏi ảnh, giảm xuống dưới ngưỡng 12 px hoặc đi vào vùng không gán bên dưới. Kết thúc hình vẽ khi đối tượng biến mất.
4. **Bắt đầu track.** Mở track ngay ở frame đầu tiên đối tượng xuất hiện và đạt kích thước tối thiểu, kể cả khi thuộc tính còn khó đọc. Thuộc tính chưa đọc được bắt đầu bằng `unknown` và được cập nhật khi đã xác định được.
5. **Thuộc tính theo thời gian.** `traffic_light.color` được thay đổi trong cùng track tại đúng frame đèn thực sự đổi màu. Các thuộc tính còn lại có một giá trị cho toàn track. Vẽ ở frame mốc (keyframe), dùng CVAT nội suy và sửa các frame có hình học bị lệch.

## Vùng không gán

- **Chữ và biểu tượng in đè lên hình** — Giờ, ngày, tốc độ, GPS và logo. Dừng `lane` hoặc `drivable` tại mép vùng in đè, để thuộc tính `occluded` dành cho che khuất đối tượng. Che tọa độ GPS trong ảnh đưa ra ngoài nhóm.
- **Nắp ca-pô và bảng táp-lô** — Loại trừ phần bên dưới đường biên nắp ca-pô. `drivable` và `lane` kết thúc ở đường biên này.
- **Bẩn kính, cần gạt, phản chiếu và giá đỡ điện thoại** — Loại trừ hình phản chiếu. Khi vết bẩn hoặc cần gạt che đối tượng, áp dụng quy tắc che khuất số 2.
- Biển số và mặt người nằm ngoài phạm vi nhãn của bài. Làm mờ các chi tiết này khi chia sẻ ảnh theo yêu cầu quyền riêng tư.

## Các ca còn cần thống nhất

- Đèn có hai tín hiệu cùng sáng, chẳng hạn đèn đỏ và mũi tên xanh. Tạm dùng màu của đèn tròn và ghi ca khó.
- Đèn vàng nhấp nháy có frame trông như tắt. Cần chọn giữa `off` và giữ `yellow`.
- Vạch mờ chỉ thấy ở một số frame. Cần quyết định giữ một track có khoảng gián đoạn hay tách track.
- Hẻm thiếu bó vỉa. Cần xác định ranh giới `drivable` khi gặp xe máy đỗ, mặt tiền cửa hàng hoặc lề đất.
- Biển tạm, biển làm thủ công và băng-rôn. Cần xác định trường hợp thuộc `traffic_sign`.
- Biển cũ và biển mới cùng ý nghĩa trên một cột. Cần thống nhất số hộp cần vẽ.
