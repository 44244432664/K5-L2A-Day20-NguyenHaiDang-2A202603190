# Guideline v1 - dự thảo chờ coach

Nhóm HaiDang. 04/12/2026. **Chưa có CR được coach duyệt; v0 vẫn có hiệu lực.** Không thay coach ghi Approve và chưa áp dụng rule mới vào nhãn.

## Quy tắc giữ từ v0

| Lớp | Hình học và thuộc tính |
|---|---|
| traffic_light | Box vỏ đèn, loại cột/countdown. color red/yellow/green/off/unknown, đổi tại đúng frame thực tế đổi màu. |
| traffic_sign | Box mặt biển gồm viền, loại cột. sign_group prohibitory/warning/mandatory/informational/auxiliary/unknown. |
| lane | Polyline **mở** theo tâm vạch, từ dưới lên trên; nối các dash của cùng vạch. line_type solid/dashed/double_solid/solid_dashed/unknown; line_color white/yellow/unknown. |
| drivable | Polygon kín của đường ô tô được phép đi, gồm đường dưới xe, giới hạn bởi bó vỉa/rào/dải phân cách; loại vỉa hè và nắp ca-pô. |

Giữ ID cho cùng vật. Che hoàn toàn tối đa 5 frame và xác định được cùng vật thì giữ ID, đặt outside trong đoạn che hoàn toàn. Che một phần ≥20% dùng occluded. Track mở/kết thúc ngay khi đạt/mất điều kiện; box cạnh ngắn tối thiểu 12 px. Dùng unknown khi quá nhỏ/mờ hoặc chưa xác định được. Thuộc tính biển/vạch bất biến toàn track; màu đèn đổi tại keyframe thật.

Vùng không gán: chữ/logo/GPS in đè, nắp ca-pô/táp-lô, phản chiếu và giá đỡ. Xe/người chỉ là vật che. Làm mờ mặt/biển số và che GPS trước khi đưa ảnh ra slide/form/bảng chung.

## Đề xuất chưa có hiệu lực

| Mã | Nội dung cần coach xem | Bằng chứng | Ảnh hưởng |
|---|---|---|---|
| CR-HaiDang-01 | Phân biệt biển chức năng giao thông và bảng thương mại. | c04 f01, c06 f01, c10 f11 | Kiểm lại 19 track sign. |
| CR-HaiDang-02 | Drivable cần khép kín và phủ đủ vùng đường, gồm phần đường dưới xe; thêm ví dụ độ phủ đạt/chưa đạt. | c02 f11, c05 f11, c09 f20 | Kiểm 10 track drivable. |
| CR-HaiDang-03 | Kiểm export ở 20 frame; nội suy khi đỉnh polygon tương ứng, bổ sung keyframe khi contour thay đổi. | c05 f11, c07 f11, c09 f20 | Kiểm lại 10 drivable. |

Số track từ personal/prelabel/summary.json: 19 sign, 17 lane, 10 drivable, 14 light. Một track có thể liên quan nhiều CR. Sau coach duyệt, ghi người duyệt/quyết định trong changelog rồi mới phát hành v1 có hiệu lực.
