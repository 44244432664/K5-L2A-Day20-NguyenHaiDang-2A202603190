# Quality Control Codes

Giữ các mã QC1-01...QC1-12 và QC2-13...QC2-20 đã dùng ở Day 11/Day 20. Các mã bổ sung cho video và dữ liệu:

| Code | Error Group | Check | Severity |
|---|---|---|---|
| QCV-21 | ID | Mỗi đối tượng giữ một ID trong suốt clip; không gộp hai đối tượng vào cùng một ID | Major |
| QCV-22 | Attributes | Không có flicker; chỉ đổi thuộc tính khi tình huống thực tế thay đổi | Major |
| QCV-23 | Geometry | Không nhảy quá 10 px giữa hai frame liền nhau nếu không phải do chuyển động | Minor |
| QCV-24 | Track Lifecycle | Track bắt đầu/kết thúc khi đối tượng vào/ra khung hình; dùng `occluded` khi bị che khuất | Major |
| QCD-25 | Source | Mỗi clip có dòng hợp lệ trong `sources.csv`, gồm nguồn và giấy phép/đồng ý. Thiếu thông tin: `Hold`; nguồn không được phép: loại clip | Critical |
| QCD-26 | Privacy | Ảnh ra khỏi thư mục nhóm đã làm mờ biển số/khuôn mặt và không để lộ GPS | Major |
| QCD-27 | Format | Đúng 20 frame/clip, rộng 1280 px, đúng tên/thứ tự và không trùng frame | Minor |

## Decision Rules

Áp dụng theo thứ tự:

1. Mẫu kiểm dưới 60 nhãn: kiểm tra thêm.
2. Có ít nhất một lỗi nghiêm trọng: `Rework` (riêng QCD-25 thiếu thông tin nguồn thì `Hold`).
3. Tỷ lệ lỗi chính vượt 5% số nhãn đã kiểm: `Rework`.
4. Còn ca chưa rõ, đang chờ coach duyệt: `Hold`.
5. Các trường hợp còn lại: `Release`.
