# Báo cáo pre-label - HaiDang

Ngày 04/12/2026. Tổng hợp theo phản hồi nhóm: “drivable chưa kín/chưa phủ hết vùng đường; traffic sign bị nhầm với biển thương mại”.

## Model và đầu ra

Pipeline riêng, không dùng gói dự phòng coach: **Grounding DINO base** (IDEA-Research/grounding-dino-base), prompt traffic light / traffic sign / road ở frame 1/6/11/16, rồi **SAM2.1 hiera-small** (facebook/sam2.1-hiera-small) tracking xuôi/ngược. Lane lấy điểm từ bộ phát hiện sơn trắng/vàng trong road mask. Màu đèn từ HSV và mode 5 frame; sign_group, line_type mặc định unknown. Mã: personal/src/sam2_prelabel.py.

Có **60 track prelabel / 10 clip**: c01=5, c02=10, c03=3, c04=6, c05=3, c06=6, c07=7, c08=14, c09=3, c10=3. Ann1 trước đợt sửa có **59 track** vì c03 không còn lane id 2. Gói hiện tại có **51 track ann1** sau khi loại 8 track traffic_sign sai và chỉnh lại 10 drivable theo phản hồi. Không suy ra ai sửa từ tài khoản chung. Hai overlap có thêm bản ann2 giống ann1; gold trống.

## Đánh giá 10 track đầu của c02 trước đợt sửa

Đề xuất rà soát theo ID 0-9 ở đầu/giữa/cuối và crop cụm tín hiệu. Đây là **gợi ý xử lý cần người review xác nhận**, chưa phải kết quả QC đã chốt hoặc lịch sử thao tác đã áp dụng. Chi tiết: reports/prelabel_review.csv.

| Lớp | Track kiểm | Accept | Edit | Delete | Missed mới ở c02 |
|---|---:|---:|---:|---:|---:|
| traffic_light | 6 | 0 | 6 | 0 | 0 xác nhận |
| traffic_sign | 3 | 0 | 2 | 1 | 0 xác nhận |
| drivable | 1 | 0 | 1 | 0 | 0 xác nhận |
| Tổng | 10 | 0 | 9 | 1 | 0 xác nhận |

Accept **0/10=0%**, Edit **9/10=90%**, Delete **1/10=10%**. Không chia missed cho 10 đầu ra, vì đối tượng bị bỏ sót nằm ngoài mẫu số model. “0 xác nhận” không chứng minh không còn thiếu nhãn.

Sáu hộp đèn gộp countdown và tín hiệu mũi tên: giữ vật đèn thật, chỉnh hộp ôm housing và loại màn hình đếm ngược theo v0. Không xoá cả cụm đèn chỉ vì thấy con số. Hai biển chỉ dẫn/đường cần sign_group và kiểm mép hộp. Track 8 là biển thương mại. Drivable cần bao đường dưới xe và dừng ở nắp ca-pô.

## Ba chỗ bỏ sót hoặc bỏ sót lớp đúng

1. **c03 f11:** vạch trắng đứt giữa mặt đường chưa có lane đúng. Prelabel lane id 2 ở phản chiếu/nắp ca-pô đã bị bỏ khỏi export hiện tại; cần bổ sung vạch thật.
2. **c04 f01:** biển tam giác cảnh báo bên phải chưa có traffic_sign. Ngược lại, id 0 bao banner quảng cáo đỏ ở dải phân cách. Có crop bằng chứng để kiểm.
3. **c07 f11:** biển cấm hình ô tô bên phải chưa có traffic_sign đúng, đang mang traffic_light id 4. Đây là bỏ sót lớp đúng kèm nhãn sai, không phải model hoàn toàn không tìm thấy vật.

Ba ví dụ thuộc nhiều clip, không cộng vào cột missed của c02. Chưa có ground truth đủ để tính recall hoặc tỷ lệ bỏ sót toàn lô.

## Lỗi xác nhận và hướng xử lý

- Phản hồi về độ kín và độ phủ thuộc lớp **drivable**: polygon cần khép kín, phủ đủ vùng đường theo guideline, gồm phần đường dưới xe và loại trừ vỉa hè, nắp ca-pô. Các lỗi lane về vạch thiếu, bám bóng/mép đường và thuộc tính là phát hiện QC riêng.
- Biển thương mại bị nhận sai ở c04 f01, c06 f01, c10 f11. Đối chiếu chức năng giao thông, không chỉ hình chữ nhật/chữ.
- Polygon bám xe và bỏ đường dưới xe. c05 f11, c09 f20 bị biến dạng trong export. write_xml đặt keyframe thưa mỗi 4 frame với contour thay số/thứ tự đỉnh; đây là nguyên nhân có khả năng góp phần, cần đối chiếu lại sau sửa.
- Preview model dùng mask từng frame, không thay thế hình học CVAT đã nội suy/import. QC dùng export đặt lên ảnh gốc.

## Quyết định cho Round 1

Dùng prelabel làm điểm bắt đầu; người review kiểm, sửa thủ công và xem cả 20 frame. Chưa có hai bản gán độc lập hoặc gold được chốt. Hướng xử lý đề xuất là **Rework**; tổng hợp sơ bộ 60 nhãn cần người review xác nhận trước khi chốt QC.

## Đã xử lý trong XML của gói hiện tại

Đã dựng lại 10 track drivable trên 200 frame thành polygon liền vùng, khép kín và không tự giao; cập nhật tương ứng hai bản overlap. Đã loại 8 track traffic_sign sai trong ann1 (11 bản sao khi tính overlap), gồm quảng cáo/bảng quán và một countdown bị gán nhầm. Trong c02, id 8 đã xoá và hình học id 9 đã sửa; sáu hộp đèn và thuộc tính nhóm biển chưa được coi là đã chốt. Các số accept/edit/delete ở trên là phân loại đầu vào trước sửa, không phải thống kê chất lượng sau sửa. Bản trước/sau giữ local để đối chiếu; cần người review kiểm lại.
