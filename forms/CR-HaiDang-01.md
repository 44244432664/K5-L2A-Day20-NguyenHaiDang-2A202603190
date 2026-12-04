# CR-HaiDang-01 - Biển giao thông và biển thương mại

- cr_id: CR-HaiDang-01
- team / proposer: HaiDang / Nguyễn Hải Đăng. AI hỗ trợ tổng hợp phản hồi và soạn form.
- evidence: c04 f01 track 0 (banner đỏ), c06 f01 track 0 (GUTA CAFE), c10 f11 track 0 (billboard); người review cần đối chiếu và xác nhận. Crop tham khảo giữ local: reports/assets/commercial_sign.jpg.
- current_rule: v0 dùng traffic_sign và sign_group; chưa có ví dụ đối chứng biển thương mại trong dữ liệu nhóm.
- problem: model nhận quảng cáo là traffic_sign. Nhóm đã phản hồi lỗi này; chưa chứng minh có bất đồng giữa annotator độc lập.
- proposed_rule: chỉ gán biển có chức năng cấm/cảnh báo/hiệu lệnh/chỉ dẫn/biển phụ giao thông. Không gán bảng tên quán, dịch vụ, quảng cáo. Biển thật chưa đọc được nhóm có thể giữ unknown và ghi ca khó; không dùng unknown để giữ một bảng thương mại rõ ràng.
- impact: rà 19 track traffic_sign prelabel, ưu tiên c04/c06/c10; quyết định từng vật, không xoá hàng loạt.
- status: Pending coach - local draft, chưa có bằng chứng gửi Google Form lớp.
- coach_note: Chưa có quyết định coach.
