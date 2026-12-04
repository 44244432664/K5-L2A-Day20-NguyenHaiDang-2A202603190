> Remote draft preserved during the merge; see the team decision note in [guideline_v0.md](guideline_v0.md).

# Guideline v0 (một trang)

- Nhóm: _TBD_ · Người viết (guideline owner): _TBD_ · Ngày: _TBD_
- Cơ sở: Guideline Road v2.0 (bản lớp dùng trong bài giảng Day 20).
- Phạm vi: chỉ gán phần tử đường. **Không** gán xe máy, ô tô, xe tải, xe buýt, người đi bộ, người đi xe đạp; các vật này chỉ là vật che khuất.
- Các lớp dưới đây được chọn sau khi xem contact sheet ở Task 0; nếu contact sheet cho thấy phần tử chiếm ưu thế khác, sửa lại bảng này trước khi gán nhãn.

## Các lớp chính (4–5 từ Road v2.0) và lý do

| Lớp | Hình học | Thuộc tính bắt buộc | Lý do |
|---|---|---|---|
| `drivable` | polygon (vùng) | — (vùng mặt đường xe chạy được; v0 chưa thêm thuộc tính) | Cần cho các hẻm và đoạn vạch mờ/không có vạch, khi đường làn mất; xác định vùng đường dùng được. |
| `lane` | polyline (đường) | `line_type`: broken (đứt) / solid (liền) / double (đôi) · `color`: white (trắng) / yellow (vàng) | Phần tử đường chủ đạo trên đoạn đường có vạch rõ; xuất hiện ở hầu hết clip ban ngày. |
| `traffic_light` | hộp chữ nhật | `color`: red (đỏ) / amber (vàng) / green (xanh) / red-amber (đỏ-vàng) / off (tắt) | Phủ ≥2 clip giao lộ; màu đèn là thuộc tính thay đổi theo thời gian. |
| `traffic_sign` | hộp chữ nhật | `sign_group`: warning (cảnh báo) / regulatory (cấm) / indicatory (chỉ dẫn) / other (khác) | Phủ ≥2 đoạn nhiều biển; nhóm biển theo phân loại biển Việt Nam trong Road v2.0. |
| `crosswalk` | nhóm polyline trên các vạch ngang đường | — | Xuất hiện tại giao lộ; gán các vạch sọc thành một track crosswalk. |

Lớp phụ (chỉ gán khi thấy rõ; chưa nằm trong bộ chính của v0): `road_curb`, `stop_line`, `road_arrow`, `road_text`.

## 5 quy tắc video quan trọng

1. **ID ổn định:** Một vật thật = một track, giữ nguyên một ID suốt 20 frame. Không bao giờ gộp hai vật khác nhau vào chung một ID. Không sao chép nhãn của vật bên cạnh cho nhanh.
2. **Xử lý che khuất:** Khi xe máy, ô tô hoặc người che một phần phần tử đường, giữ nguyên track cũ và đặt `occluded = true` ở các frame bị che. Không xóa hay kết thúc track chỉ vì vật bị che vài frame. Vẽ phần còn thấy được; nối lại track cũ khi vật lộ ra.
3. **Khi nào kết thúc track:** Chỉ đóng track khi vật ra khỏi khung hình hẳn, hoặc bị che đến hết clip. Kết thúc ở frame cuối cùng mà vật còn thấy; không để track mở cho một vật đã biến mất từ các frame trước.
4. **Khi nào mở track mới:** Mở track mới khi vật vừa xuất hiện trong khung. Nếu vật lộ lại sau khi che khuất mà không chắc chắn là cùng một vật, mở track mới và ghi nghi vấn vào edge-case log; không ép dùng ID cũ.
5. **Thuộc tính thay đổi theo thời gian:** Chỉ đổi thuộc tính đúng tại frame mà thực tế đổi (ví dụ đúng frame đèn chuyển đỏ → xanh). Giữa hai frame liền nhau, thuộc tính không được nhảy qua lại (flicker); còn lại kế thừa thuộc tính của frame trước.

## Vùng không gán

Chữ in đè (giờ, tốc độ, GPS), capo xe, bẩn kính:

- Chữ in sẵn trên hình: đồng hồ giờ, tốc độ, số đếm ngược, tọa độ GPS, watermark/logo/sticker không thuộc cảnh đường.
- Capo (mũi) xe, gương chiếu hậu, trụ A / khung kính chắn gió.
- Vết bẩn, vết xước, giọt nước trên kính; vùng chói nắng / lóa không đọc được mặt đường.
- Phản chiếu trên kính không phải phần tử đường thật.
- Các vật ngoài phạm vi đã nêu ở trên (xe, xe hai bánh, người đi bộ, người đi xe đạp).

## Ca còn chưa rõ

1. Vạch làn mờ/phai trong hẻm: gán là `lane` khi thấy dưới một nửa đường, hay để trống không gán?
2. Biển bị xe máy che quá nửa: gán track một phần, hay bỏ qua?
3. Đèn tắt, hoặc sáng lẫn đỏ + vàng, hoặc chỉ thấy số đếm ngược: ghi giá trị `color` nào?
4. Vạch làn bị xe che nhiều frame rồi lộ lại: bao nhiêu frame bị che thì vẫn được giữ ID cũ?
5. Biển cũ phai cạnh biển cấm mới: phân `sign_group` thế nào khi không đọc rõ chữ/hình?
