# Guideline v1 - dự thảo chờ coach

> **Trạng thái:** Nhóm HaiDang, 04/12/2026. **Chưa có CR nào được coach duyệt; guideline v0 vẫn có hiệu lực.** Không tự ghi Approve/Reject/Need info; mọi quy tắc ở mục 2 đều **chưa áp dụng** vào nhãn. Schema nhãn hiện tại: `scripts/cvat/labels.json` (4 lớp).

## 1. Quy tắc đang áp dụng (giữ nguyên từ v0)

### Lớp và thuộc tính

| Lớp | Hình học | Thuộc tính bắt buộc | Quy tắc vẽ theo v0 |
|---|---|---|---|
| `traffic_light` — đèn giao thông | Hộp chữ nhật | `color`: `red` / `yellow` / `green` / `off` / `unknown`. Thuộc tính thay đổi theo thời gian. | Hộp ôm sát vỏ đèn, gồm viền, loại cột và màn hình đếm ngược; chỉ gán tín hiệu hướng về phía xe, cạnh ngắn tối thiểu **12 px**. |
| `traffic_sign` — biển báo | Hộp chữ nhật | `sign_group`: `prohibitory` / `warning` / `mandatory` / `informational` / `auxiliary` / `unknown`. | Hộp ôm mặt biển gồm viền, loại cột. Biển phụ bên dưới vẽ hộp riêng, `sign_group=auxiliary`. Chỉ gán biển đọc được ở phía xe quan sát. |
| `lane` — vạch làn | Polyline mở | `line_type`: `solid` / `dashed` / `double_solid` / `solid_dashed` / `unknown`; `line_color`: `white` / `yellow` / `unknown`. | Một polyline theo tâm vạch, điểm từ dưới ảnh lên trên đến chỗ còn phân biệt được vạch. Vạch đứt nối các dash về cùng một vạch; vạch đôi theo đường giữa. |
| `drivable` — vùng xe chạy được | Đa giác kín | Chưa thêm thuộc tính. | Đa giác bề mặt đường ô tô được phép đi, gồm cả hai chiều, giới hạn bởi bó vỉa/rào/dải phân cách; loại vỉa hè và nắp ca-pô; gồm mặt đường nằm dưới xe. |

### Năm quy tắc video

1. **ID ổn định:** mỗi vật thật một track xuyên suốt clip; mỗi ID chỉ thuộc một vật, mỗi vạch một track riêng.
2. **Che khuất:** che một phần ≥20% đặt `occluded` ở frame bị che và giữ track. Che hoàn toàn tối đa **5 frame (1 giây)** rồi xuất hiện lại ở vị trí dự kiến thì giữ ID cũ, đặt `outside` ở đoạn che hoàn toàn; che quá 5 frame hoặc chưa chắc cùng vật thì mở track mới và ghi `edge_cases.csv`.
3. **Kết thúc track:** đặt `outside` tại frame đầu tiên vật ra khỏi ảnh, xuống dưới 12 px hoặc vào vùng không gán; kết thúc hình vẽ khi vật biến mất.
4. **Bắt đầu track:** mở track ngay frame vật xuất hiện và đạt kích thước tối thiểu; thuộc tính chưa đọc được bắt đầu `unknown`, cập nhật khi xác định được.
5. **Thuộc tính theo thời gian:** `traffic_light.color` đổi tại đúng frame đèn thực sự đổi màu trong cùng track; thuộc tính biển/vạch bất biến toàn track. Vẽ ở keyframe, để CVAT nội suy và sửa các frame lệch.

### Vùng không gán

- Chữ/logo/GPS/tốc độ/ngày in đè lên hình; `lane`/`drivable` dừng ở mép vùng in đè (không dùng `occluded` cho vùng này).
- Nắp ca-pô, bảng táp-lô; bẩn kính, cần gạt, phản chiếu, giá đỡ điện thoại.
- Xe và người chỉ là vật che khuất, không gán lớp. Biển số, mặt người ngoài phạm vi nhãn; làm mờ và che GPS trước khi đưa ảnh ra slide/form/bảng chung.

### Lớp ngoài phạm vi v0

`road_curb`, `crosswalk`, `stop_line`, `road_arrow`, `road_text` chưa gán. Bổ sung lớp mới phải đề xuất qua form CR, không tự thêm trong lúc gán.

## 2. Đề xuất thay đổi (chưa hiệu lực, chờ coach duyệt)

### CR-HaiDang-01 — Phân biệt biển giao thông và biển thương mại
- **Liên quan EC:** EC-02 (c04 f01), EC-03 (c06 f01), EC-04 (c02 f11), EC-06 (c07 f11).
- **Bằng chứng:** c04 f01 track 0 (banner đỏ), c06 f01 track 0 (GUTA CAFE), c10 f11 track 0 (billboard); c07 f11 track 4 (biển cấm hình ô tô bị gán nhầm `traffic_light`).
- **Quy tắc hiện tại:** v0 dùng `traffic_sign` + `sign_group`, chưa có ví dụ đối chứng biển thương mại trong dữ liệu nhóm.
- **Đề xuất:** chỉ gán biển có chức năng cấm / cảnh báo / hiệu lệnh / chỉ dẫn / biển phụ giao thông. **Không** gán bảng tên quán, dịch vụ, quảng cáo. Biển giao thông thật nhưng chưa đọc được nhóm thì giữ `unknown` và ghi ca khó; không dùng `unknown` để giữ một bảng thương mại đã nhận diện rõ. Biển cấm/hiệu lệnh gán đúng lớp `traffic_sign`, không gán nhầm thành `traffic_light`.
- **Ảnh hưởng:** rà 19 track `traffic_sign` prelabel, ưu tiên c04/c06/c10; reviewer quyết định giữ/sửa/xoá từng vật, không xoá hàng loạt theo clip.
- **Trạng thái:** Pending coach — bản dự thảo local, chưa gửi form lớp và chưa có quyết định coach.

### CR-HaiDang-02 — Độ kín và độ phủ vùng `drivable`
- **Liên quan EC:** EC-01 (c02 f11), EC-07 (c09 f20).
- **Bằng chứng:** c02 f11 track 9 bỏ đường dưới xe và bao nắp ca-pô; c05 f11 track 0 và c09 f20 track 1 polygon biến dạng, không phủ đủ vùng đường.
- **Quy tắc hiện tại:** v0 đã yêu cầu polygon kín gồm đường dưới xe, giới hạn bó vỉa/rào/dải phân cách, loại vỉa hè và nắp ca-pô.
- **Đề xuất:** kiểm polygon khép kín và phủ đủ bề mặt đường theo guideline; nối vùng đường dưới xe theo ranh giới có bằng chứng, **không khoét quanh từng xe**; loại vỉa hè và nắp ca-pô, dùng `occluded` theo v0. Bổ sung ví dụ độ phủ đạt/chưa đạt và kiểm đủ 20 frame sau sửa.
- **Ảnh hưởng:** rà 10 track `drivable` prelabel trên 200 frame; đây chủ yếu làm rõ cách áp dụng v0 về vùng đường và kiểm độ phủ.
- **Trạng thái:** Pending coach — bản dự thảo local.

### CR-HaiDang-03 — Kiểm polygon sau nội suy và import
- **Liên quan EC:** EC-05 (c05 f11).
- **Bằng chứng:** c05 f11 track 0, c07 f11 track 2, c09 f20 track 1; polygon trong export co/giao chéo, khác hình mask preview.
- **Quy tắc hiện tại:** v0 yêu cầu keyframe/nội suy ổn định và sửa frame lệch; chưa có bước đối chiếu preview với XML đã import.
- **Đề xuất:** reviewer kiểm export sau import trên cả 20 frame. Chỉ nội suy polygon khi số/thứ tự đỉnh tương ứng; nếu không giữ được tương ứng, thêm keyframe hoặc vẽ lại contour ổn định. Không chốt polygon tự giao, co sụp hoặc mất vùng đường.
- **Ảnh hưởng:** rà 10 `drivable` và các `lane` có hình gãy; giữ bản trước/sau đối chiếu, lưu lịch sử Round 1.
- **Trạng thái:** Pending coach — bản dự thảo local.

## 3. Quy trình duyệt và cập nhật v1

- **Approve:** chuyển quy tắc đã duyệt sang mục 1; ghi `changelog.md` với Form ID, người duyệt và quyết định, đặt `Applied=Yes`.
- **Need info:** bổ sung bằng chứng theo yêu cầu, vẫn giữ trạng thái pending.
- **Reject:** không đưa quy tắc vào v1; giữ lý do trong changelog.
- **EC-08 (c05 camera nhìn nghiêng):** là lỗi dữ liệu loại D, chờ coach xác nhận chấp nhận hay loại clip; **không** phải quy tắc nhãn và không đưa vào mục 2.

## 4. Số liệu prelabel tham chiếu

Bộ prelabel Grounding DINO + SAM2.1 gồm **60 track / 10 clip**: 19 `traffic_sign`, 17 `lane`, 10 `drivable`, 14 `traffic_light`. Một track có thể liên quan nhiều CR. Sau khi coach duyệt CR, ghi người duyệt/quyết định trong `changelog.md` rồi mới phát hành v1 có hiệu lực.
