# Quy tắc lab

## Quy tắc dữ liệu

- Mỗi nhóm cần 10 video khác nhau.
- Mỗi video chỉ lấy 1 đoạn 4 giây.
- Mỗi clip cần đúng 20 frame.
- Frame lấy ở 5 fps.
- Frame xuất ra có chiều rộng 1280 px.
- Tối thiểu 4 loại cảnh bắt buộc phải xuất hiện.
- Video gốc không được quay khi người quay đang lái xe.

## Nguồn được phép

Chỉ dùng một trong ba nguồn:

1. Nhóm tự quay.
2. Camera hành trình hoặc điện thoại của người thân có đồng ý dùng nội bộ.
3. Video có Creative Commons hoặc giấy phép tương đương.

Mỗi clip phải có dòng hợp lệ trong `data/sources.csv`.

## Nguồn không được phép

- Video Standard YouTube License.
- Video đăng lại TikTok/Facebook không rõ chủ.
- Clip tai nạn.
- Dataset có điều khoản riêng chưa đọc.
- Video cầm tay rung mạnh.
- Video đã ghép hoặc chỉnh màu mạnh.
- Clip không ghi được nguồn hoặc quyền sử dụng.

## Quy tắc quyền riêng tư

- Không gán biển số xe hoặc khuôn mặt.
- Không chia sẻ tọa độ GPS.
- Không đăng công khai dữ liệu hoặc frame chưa làm mờ.
- Khi đưa ảnh ra slide, form hoặc bảng chung, phải làm mờ biển số và khuôn mặt.
- Không gửi video gốc qua email.

## Quy tắc gán nhãn

- Chỉ gán phần tử đường theo Guideline Road v2.0.
- Không gán xe, người, xe đạp hoặc xe máy.
- Mỗi vật phải giữ một ID suốt clip.
- Đánh dấu `occluded` khi vật bị che.
- Thuộc tính chỉ đổi khi thực tế đổi.
- Không giật hình vẽ giữa các frame.
- Track bắt đầu và kết thúc đúng lúc vật vào/ra khỏi hình.

## Quy tắc guideline

- Không sửa guideline bằng lời nói.
- Mọi thay đổi phải có form đề xuất.
- Form có mã `CR-team-number`.
- Guideline mới phải ghi bằng chứng clip và frame.
- Guideline mới phải nêu ảnh hưởng đến nhãn đã gán.
- Chỉ coach duyệt form mới đưa rule vào guideline v1.

## Phân loại thay đổi guideline

| Loại | Hành động |
|---|---|
| Approve | Áp dụng rule mới vào guideline v1 |
| Need info | Bổ sung bằng chứng hoặc ảnh hưởng |
| Reject | Không áp dụng rule |

## Quy tắc quyết định

Mẫu kiểm không đủ 60 nhãn phải kiểm thêm.

| Điều kiện | Quyết định |
|---|---|
| Có từ 1 lỗi nặng | Rework |
| Thiếu nguồn hoặc giấy phép | Hold |
| Lỗi chính vượt 5% | Rework |
| Còn ca chờ coach duyệt | Hold |
| Không còn lỗi nặng hoặc chính vượt ngưỡng | Release |
