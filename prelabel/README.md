# Pre-labels (Task 2) - For Team Members

Mỗi clip có một file XML theo định dạng **CVAT for video 1.1**; file không chứa ảnh vì frame nằm trong
`frames/cNN/`. Pipeline và các hạn chế đã biết được ghi trong `reports/prelabel_report.md`.

| File | Tracks | File | Tracks |
|---|---:|---|---:|
| `teamA_c01_prelabel.xml` | 5 | `teamA_c06_prelabel.xml` | 6 |
| `teamA_c02_prelabel.xml` (overlap) | 10 | `teamA_c07_prelabel.xml` (overlap) | 7 |
| `teamA_c03_prelabel.xml` | 3 | `teamA_c08_prelabel.xml` | 14 |
| `teamA_c04_prelabel.xml` | 6 | `teamA_c09_prelabel.xml` | 3 |
| `teamA_c05_prelabel.xml` | 3 | `teamA_c10_prelabel.xml` | 3 |

## Import Pre-labels into CVAT Tasks

1. Task phải có đúng 20 frame của clip (`team_cNN_001`...`team_cNN_020`, sắp theo thứ tự tự nhiên) và
   4 lớp trong `scripts/cvat/labels.json`: `traffic_light`, `traffic_sign`, `drivable`, `lane`.
2. Mở task, chọn **Actions → Upload annotations**, định dạng **CVAT 1.1**, rồi chọn file XML tương ứng.
   Tải lên sẽ thay thế các annotation đang có trong task.
3. Với overlap `c02`, `c07`, mỗi annotator nhập cùng file vào task `annN` riêng rồi tự sửa, không trao đổi
   trước Task 5. **Không** nhập file vào task `gold`.

## Review Checklist for Guideline v0

- `sign_group` và `line_type` đang là `unknown`; cần xác định lại. `traffic_light.color` và `lane.line_color`
  chỉ là giá trị dự đoán.
- Các lỗi cần chú ý: mask `drivable` bị cắt quanh xe hoặc lấn vào capo; màn hình đếm ngược bị đóng khung
  thành `traffic_light` (xoá nhãn nhầm); biển hiệu cửa hàng bị nhận thành `traffic_sign` (xoá nhãn nhầm);
  vạch làn bị thiếu hoặc chỉ có một đoạn ngắn (c02, c10 hiện không có track lane).
- Ghi số track giữ nguyên, sửa, xoá và số đối tượng model bỏ sót vào `reports/prelabel_report.md`.
