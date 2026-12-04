# Exit ticket - bản trả lời dự thảo

Các câu dưới đây bám theo ba chủ đề trong tài liệu Lab Day 20. Có thể dùng để điền vào form lớp; nếu form đưa số liệu hoặc lựa chọn cụ thể khác, hãy thay ví dụ cho đúng câu hỏi. File này không phải bằng chứng form đã được gửi.

## 1. Tính F1

F1 = 2 × TP / (2 × TP + FP + FN). Ví dụ, nếu TP = 8, FP = 2 và FN = 2 thì F1 = 16 / (16 + 2 + 2) = **0,80**. F1 càng cao thì độ khớp giữa hai bộ nhãn càng tốt; cần đọc cùng precision/recall và biết rõ dữ liệu nào được dùng để tính.

Trong báo cáo overlap của nhóm, F1 = 1,00 là độ giống kỹ thuật giữa hai bản annotation có cùng nội dung, không phải kết quả của hai lượt gán độc lập và không chứng minh nhãn đúng.

## 2. Đếm flicker

Flicker là thuộc tính đổi qua lại giữa các frame dù đối tượng ngoài thực tế không đổi. Ví dụ, chuỗi đèn **đỏ → xanh → đỏ** trong ba frame liên tiếp là một ứng viên flicker nếu ảnh gốc cho thấy đèn không thực sự đổi màu. Cần xem chuỗi ảnh để xác nhận, không chỉ đếm mọi lần thuộc tính thay đổi.

Trong XML overlap hiện có, bước quét tự động không tìm thấy mẫu A-B-A: **0/144** cửa sổ thuộc tính ở c02 và **0/77** ở c07 cho mỗi bản annotator. Đây là kết quả máy quét trên bản hiện có, chưa phải xác nhận thủ công rằng không có flicker thật.

## 3. Chọn nguồn video hợp lệ

Chọn video tự quay an toàn, video camera hành trình có sự đồng ý của chủ xe, hoặc video mà trang nguồn ghi rõ giấy phép Creative Commons cho phép sử dụng trong phạm vi bài học. Ghi URL/tên kênh, giấy phép và thời điểm bắt đầu đoạn cắt. Không xem giấy phép YouTube tiêu chuẩn là giấy phép Creative Commons.

Trong bảng nguồn của nhóm, 10 URL được ghi nhận có metadata Creative Commons Attribution khi kiểm tra ngày 04/12/2026. Tuy vậy, góc quay và điều kiện an toàn của c05 vẫn cần reviewer/coach xác nhận trước khi kết luận toàn bộ dữ liệu hợp lệ.

**Trạng thái:** cần tự điền/gửi form exit ticket của lớp; tài liệu lab trong repo không kèm đường dẫn form hoặc biên nhận gửi.
