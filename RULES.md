# Lab Rules

## Data Requirements

- Mỗi nhóm cần 10 video khác nhau.
- Mỗi video chỉ lấy một đoạn liên tục dài 4 giây.
- Mỗi clip phải có đúng 20 frame.
- Tốc độ trích xuất là 5 frame/giây.
- Frame xuất ra phải rộng 1280 px.
- Bộ dữ liệu phải có ít nhất 2 clip cho mỗi loại cảnh bắt buộc.
- Không quay video khi người quay đang lái xe.

## Allowed Sources

Chỉ sử dụng một trong các nguồn sau:

1. Video do nhóm tự quay.
2. Camera hành trình hoặc điện thoại của người thân, có sự đồng ý cho sử dụng nội bộ.
3. Video có giấy phép Creative Commons hoặc giấy phép tương đương.

Mỗi clip phải có dòng thông tin nguồn hợp lệ trong `sources.csv`.

## Disallowed Sources

- Video YouTube dùng giấy phép tiêu chuẩn (Standard YouTube License).
- Video đăng lại trên TikTok/Facebook mà không rõ chủ sở hữu.
- Clip tai nạn.
- Bộ dữ liệu có điều khoản riêng mà nhóm chưa đọc.
- Video cầm tay rung mạnh.
- Video đã ghép hoặc chỉnh màu mạnh.
- Clip không ghi được nguồn hoặc quyền sử dụng.

## Privacy

- Không gán nhãn biển số xe hoặc khuôn mặt.
- Không chia sẻ tọa độ GPS.
- Không đăng công khai dữ liệu hoặc frame chưa được làm mờ.
- Trước khi đưa ảnh vào slide, form hoặc bảng chung, phải làm mờ biển số và khuôn mặt.
- Không gửi video gốc qua email.

## Annotation Rules

- Chỉ gán phần tử đường theo Guideline Road v2.0.
- Không gán nhãn xe, người, xe đạp hoặc xe máy.
- Mỗi đối tượng phải giữ nguyên một ID trong suốt clip.
- Đánh dấu `occluded` khi đối tượng bị che khuất.
- Chỉ thay đổi thuộc tính khi tình huống thực tế thay đổi.
- Tránh để hình vẽ nhảy giữa các frame.
- Track bắt đầu và kết thúc đúng lúc đối tượng vào hoặc ra khỏi khung hình.

## Guideline Changes

- Không thay đổi guideline chỉ bằng trao đổi miệng.
- Mọi thay đổi phải có form đề xuất.
- Mã form theo mẫu `CR-team-number`.
- Quy tắc mới phải có bằng chứng clip và frame.
- Nêu rõ quy tắc mới ảnh hưởng thế nào đến nhãn đã gán.
- Chỉ thêm quy tắc vào guideline v1 sau khi coach duyệt.

## Change Request Status

| Status | Hành động |
|---|---|
| `Approve` | Áp dụng quy tắc mới vào guideline v1 |
| `Need info` | Bổ sung bằng chứng hoặc thông tin ảnh hưởng |
| `Reject` | Không áp dụng quy tắc mới |

## Quality Decision Rules

Nếu mẫu kiểm chưa đủ 60 nhãn, cần kiểm tra thêm.

| Condition | Decision |
|---|---|
| Có ít nhất một lỗi nghiêm trọng | `Rework` |
| Thiếu nguồn hoặc giấy phép | `Hold` |
| Tỷ lệ lỗi chính vượt 5% | `Rework` |
| Còn trường hợp chưa rõ, đang chờ coach duyệt | `Hold` |
| Không có lỗi nghiêm trọng và lỗi chính không vượt ngưỡng | `Release` |
