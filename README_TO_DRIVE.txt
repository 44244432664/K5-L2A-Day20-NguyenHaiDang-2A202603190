GÓI TO_DRIVE - HAI DANG - LAB NGÀY 20

Đóng gói từ các file local hiện có theo danh sách trong ảnh.
Có sources.csv, contact sheet, 200 frame (10 clip × 20), hai PDF guideline,
changelog, 14 XML CVAT for video 1.1, báo cáo IAA/prelabel, edge-case log,
ba form CR, phiếu QC, memo, báo cáo tổng hợp lab_report.md, exit_ticket.md và retro.md.
Không chứa video gốc, script, log công cụ, thông tin đăng nhập hoặc ảnh review phụ.

TRẠNG THÁI CẦN BIẾT
- Hai export gold c02/c07 hiện có 0 track; chưa phải team-gold hoàn chỉnh.
- Guideline v1 và ba form CR là dự thảo, chưa có quyết định coach.
- IAA hai round độc lập và xác nhận QC thủ công chưa được ghi nhận đầy đủ.
- XML annotator đã chỉnh theo hai phản hồi: vùng drivable liền/khép kín và
  loại nhãn biển thương mại/sai đối tượng. Có 10 drivable/200 frame sửa;
  tính các bản overlap là 240 polygon. Ann1 giảm từ 59 còn 51 track sau khi
  loại 8 traffic_sign sai (11 bản sao track khi tính overlap).
- Đã xem chuỗi ảnh chồng nhãn của 20 frame/clip và kiểm hình học/tính hợp lệ XML.
  Đây là bản sửa theo phản hồi, chưa có nhãn chuẩn người QC để tính mức giống.
- qc2_sheet.csv lưu phiếu TRƯỚC SỬA và trạng thái xử lý sau sửa; các số
  13/44/73.33% không phải kết quả QC của bản XML đã sửa. Cần kiểm lại để chốt.
- exit_ticket.md là tài liệu chuẩn bị, chưa phải bằng chứng đã nộp form lớp;
  retro.md cần người học xác nhận theo trải nghiệm cá nhân.
- present.pdf là PDF tham khảo 5 trang đã đồng bộ theo bản XML hiện tại;
  chỉ kèm theo danh sách trong ảnh, không khôi phục yêu cầu thuyết trình.
- Theo chỉ dẫn coach cập nhật trước đó, bản gửi coach chỉ cần lab_report.md.
  ZIP này gom bộ tài liệu/dữ liệu theo ảnh cho Drive, không tự xác nhận đạt lab.

Bản gốc trước sửa giữ riêng local. ZIP chỉ lưu local, không commit hoặc push GitHub.
Các report, form, CSV, PDF và XML trong gói được lưu trên GitHub theo yêu cầu
cập nhật của nhóm. Toàn bộ ảnh, video, script, log và bản sao lưu giữ local.
