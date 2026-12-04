# CR-HaiDang-03 - Kiểm polygon sau nội suy

- cr_id: CR-HaiDang-03
- team / proposer: HaiDang / Nguyễn Hải Đăng. AI hỗ trợ kiểm tra kỹ thuật và soạn form; người review xác nhận hình học.
- evidence: c05 f11 track 0, c07 f11 track 2, c09 f20 track 1; người review cần đối chiếu và xác nhận. Render và crop tham khảo giữ local: personal/review/ và reports/assets/polygon_collapse.jpg.
- current_rule: v0 yêu cầu keyframe/nội suy ổn định và sửa frame lệch; chưa có bước đối chiếu preview mask và export.
- problem: contour thay số/thứ tự đỉnh có thể co/giao chéo khi nội suy. Preview dùng mask từng frame che khuất lỗi XML. write_xml phát keyframe mỗi 4 frame; cần kiểm quan hệ nhân quả khi sửa pipeline.
- proposed_rule: kiểm export sau import trên 20 frame; chỉ nội suy polygon khi số/thứ tự đỉnh tương ứng. Nếu không giữ được tương ứng, thêm keyframe hoặc vẽ lại contour ổn định. Không chốt polygon tự giao/collapse.
- impact: rà 10 drivable và lane có hình gãy; lưu bản gốc cùng bản sửa, giữ lịch sử Round 1.
- status: Pending coach - local draft, chưa có bằng chứng gửi form lớp.
- coach_note: Chưa có quyết định coach.
