# CR-HaiDang-02 - Độ kín và độ phủ vùng drivable

- cr_id: CR-HaiDang-02
- team / proposer: HaiDang / Nguyễn Hải Đăng. AI hỗ trợ tổng hợp phản hồi và soạn form.
- evidence: c02 f11 track 9 bỏ phần đường dưới xe và bao nắp ca-pô; c05 f11 track 0 và c09 f20 track 1 có polygon biến dạng, không phủ đủ vùng đường; người review cần đối chiếu và xác nhận. Crop tham khảo giữ local: reports/assets/polygon_collapse.jpg.
- current_rule: v0 dùng drivable polygon kín gồm phần đường dưới xe, giới hạn bởi bó vỉa/rào/dải phân cách, loại vỉa hè và nắp ca-pô.
- problem: nhóm phản hồi “drivable chưa kín/chưa phủ hết vùng đường”. Nhãn hiện có bám silhouette xe, bỏ phần đường bị xe che hoặc co/giao chéo, làm vùng drivable không đầy đủ.
- proposed_rule: kiểm polygon drivable khép kín và phủ đủ bề mặt đường theo guideline; nối vùng đường dưới xe theo ranh giới có bằng chứng, không khoét quanh từng xe. Loại vỉa hè và nắp ca-pô, dùng occluded theo v0 và kiểm cả 20 frame. Bổ sung ví dụ độ phủ đạt/chưa đạt.
- impact: rà 10 track drivable prelabel trên 200 frame. Đây chủ yếu là làm rõ cách áp dụng v0 về vùng đường và kiểm độ phủ.
- status: Pending coach - local draft, chưa có bằng chứng gửi form lớp.
- coach_note: Chưa có quyết định coach.
