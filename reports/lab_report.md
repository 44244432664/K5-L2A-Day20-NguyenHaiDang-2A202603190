# Báo cáo Lab Ngày 20 - HaiDang

Nguyễn Hải Đăng - 2A202603190. Ngày 04/12/2026. Chuẩn đối chiếu: **personal/Lab_Day_20.html**, các mục 3, 6, 7, 8 và 10. Người review chịu trách nhiệm kiểm hình ảnh, xác nhận mã/mức lỗi, sửa nhãn và chốt kết quả QC; coach quyết định phê duyệt các CR.

**Hướng xử lý đề xuất: REWORK.**

**Phạm vi gửi coach:** chỉ gửi báo cáo này. Bộ tài liệu trong gói Drive gồm report, form, CSV, PDF và XML được lưu trên GitHub theo yêu cầu cập nhật của nhóm. Video, frame, ảnh review, bản sao lưu annotation và log kiểm tra giữ local; báo cáo gửi coach không đính kèm ảnh.

## Task 0 - Dữ liệu

- 10 clip × 20 JPG = **200 frame**, toàn bộ rộng **1280 px**, tên/thứ tự đúng, **0 cặp trùng byte**. c09 giữ tỷ lệ 4:3 (1280×960), các clip khác 16:9 (1280×720).
- Nguồn của 10 URL đều trả metadata **Creative Commons Attribution license (reuse allowed)** khi kiểm trực tiếp ngày 04/12/2026. Bằng chứng có URL/kênh/ngày upload ở reports/evidence/source_verification.json. Ngày upload không được dùng làm ngày quay; recorded_date vẫn để trống vì chưa biết.
- Sửa video_file trong sources.csv theo container gốc thực tế và đồng bộ data/sources.csv. Metadata hiện tại của nguồn c09 ghi kênh Hong Xuan, khác tên cũ trong bảng; đã cập nhật theo nguồn.
- Raw trên máy là snippet khoảng **8 giây**. Đối chiếu tất cả 20 frame mỗi clip với raw giải mã ở 5 fps: cả 10 clip khớp chuỗi bắt đầu **1.0 giây** trong snippet. Sai khác RGB trung bình ở thumbnail 1.80-4.43/255, lỗi lớn nhất từng frame <5/255. Đây là xác minh gần đúng chuỗi ảnh, chưa chứng minh thời điểm tuyệt đối trong video online.
- 20 mẫu ở 5 fps đại diện cửa sổ **4 giây**; từ tâm frame đầu đến tâm frame cuối là 3.8 giây, không nhầm thành chỉ có 3.8 giây clip.
- Cảnh giao lộ có đèn: c02/c08; vạch rõ: c01/c04; vạch mờ/không rõ: c03/c07/c10; nhiều biển giao thông: c02/c08. Có đêm c07/c10, mưa/đường ướt c02/c09. Cảnh thuộc nhiều nhóm.
- c05 quay lệch sang bên, cần reviewer/coach xác nhận có đáp ứng yêu cầu camera nhìn trước hay loại clip. Camera gắn cố định và người quay không phải người lái chưa có bằng chứng độc lập; không tự đánh dấu đạt an toàn.

Bằng chứng: dataset_check.json, frame_timing.json, source_verification.json trong reports/evidence/.

## Task 1 - Guideline

Có bốn lớp: traffic_light, traffic_sign, lane, drivable. Giữ guideline_v0.md đã có; tạo PDF v0 một trang tóm đủ lớp/thuộc tính, quy tắc ID/che khuất/vòng đời, vùng không gán và ca chưa rõ. Chưa có bằng chứng mỗi annotator đã gán thử ba frame riêng.

Phản hồi của nhóm là **“drivable chưa kín/chưa phủ hết vùng đường”**: polygon cần khép kín, phủ đủ bề mặt đường theo guideline, gồm phần đường dưới xe và loại trừ vỉa hè, nắp ca-pô. Các lỗi lane được ghi riêng theo quan sát QC.

## Task 2 - Prelabel

Model: Grounding DINO + SAM2.1, pipeline riêng. **60 track prelabel** gồm 19 traffic_sign, 17 lane, 10 drivable, 14 traffic_light. Trước đợt sửa theo phản hồi, ann1 export có 59 track vì c03 không còn lane giả trên nắp ca-pô. Bản XML trong gói hiện còn 51 track ann1 sau khi loại 8 track traffic_sign sai; số track model ban đầu vẫn là 60.

Đề xuất xử lý 10 track đầu c02 để xác nhận: **0 accept, 9 edit, 1 delete**, tương ứng **0%, 90%, 10%**. Đây là danh sách cần rà soát, chưa phải thao tác sửa đã áp dụng hoặc kết quả QC đã chốt. Có ba vị trí cần kiểm về thiếu nhãn/lớp đúng ở c03 f11, c04 f01 và c07 f11. Chi tiết trong prelabel_report.md và prelabel_review.csv.

## Task 3-4 - Export và đồng thuận

Gói có **14 XML CVAT for video 1.1**: 8 clip riêng, 4 bản annotator của 2 overlap, 2 task gold rỗng. Các bản annotator đã được điều chỉnh local theo hai phản hồi về drivable và biển thương mại; bản gốc CVAT được lưu riêng, chưa ghi đè annotation trên server. Snapshot có JSON, ZIP không kèm ảnh, XML và hash. Các file gold rỗng được giữ để thể hiện đúng trạng thái nguồn, không phải team-gold hoàn chỉnh.

Hai cặp overlap ann1/ann2 giống nhau hoàn toàn. Concordance tính trên 10 frame/clip cho F1 **1.000 ở mọi lớp có mặt**, polyline c07 **0.00 px**, kappa màu đèn c02 **1.000**, tương ứng ID switch **0**. Các thuộc tính có biên hằng trả kappa **N/A**, không trả 1. Quét 20 frame có **0/144** cửa sổ A-B-A ở c02 và **0/77** ở c07 cho mỗi bản.

Các số này là đối chiếu kỹ thuật giữa các export hiện có. Chưa có dữ liệu hai round gán nhãn độc lập để báo cáo IAA v0/v1 hoặc mức cải thiện. Phương pháp và lệnh chạy trong iaa_report.md.

### XML đã điều chỉnh theo hai phản hồi

- **Drivable:** chỉnh 10 track duy nhất trên 200 frame, giữ vùng đường liền và khép kín, bao phần đường dưới xe, loại nắp ca-pô/vỉa hè theo ranh giới nhìn được. Mỗi frame có hình học tường minh và thứ tự đỉnh nhất quán để tránh co/giao chéo khi nội suy. Hai bản overlap được cập nhật tương ứng, tổng cộng 240 hình polygon trong 12 file annotator.
- **Traffic_sign:** loại 8 track sai trong bộ ann1: c02 id 8 (TÂM QUÁN), c03 id 0 (billboard), c04 id 0 (banner quảng cáo), c06 id 0 (GUTA CAFE), c07 id 0/1 (bảng thương mại), c08 id 2 (countdown gán nhầm thành biển), c10 id 0 (billboard). Tính thêm bản overlap có 11 bản sao track bị loại.
- **Kiểm tra file:** các polygon có diện tích khác 0, tọa độ trong ảnh, không tự giao và đủ 20 frame; đã xem ảnh chồng nhãn theo chuỗi 20 frame của từng clip. Các lớp/track khác được giữ nguyên trong đợt sửa này.
- **Giới hạn:** đợt sửa xử lý đúng hai phản hồi đã nêu, không thay thế việc kiểm lại toàn bộ lớp nhãn. Các lỗi lane, hộp đèn/countdown và nhóm biển còn lại cần đối chiếu tiếp. Chưa có nhãn chuẩn người QC để đo độ giống định lượng; hai gold vẫn rỗng và chưa được coi là team-gold.

## Task 5 - Edge case và CR

Ghi **8 ca** có clip/frame, hiện tượng trong nhãn hiện có và phân loại A-D đề xuất trong edge_cases.csv; data/edge_cases.csv là bản đồng bộ. Danh sách kết hợp phản hồi nhóm với các vị trí được công cụ hỗ trợ chỉ ra để người review đối chiếu; chưa phải biên bản bất đồng giữa các annotator độc lập.

| Mã    | Clip / frame / track                          | Hiện tượng ghi nhận trước điều chỉnh                                                                                                          | Loại đề xuất                  | Hướng xử lý / CR                                                                                                                                                   |
| ----- | --------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| EC-01 | c02 / f11 / drivable 9                        | Polygon bám quanh xe, bỏ phần đường dưới xe và bao xuống nắp ca-pô, phù hợp phản hồi “drivable chưa kín/chưa phủ hết vùng đường”.             | A - nhãn chưa đúng quy tắc v0 | Vẽ vùng đường liền, khép kín theo ranh giới có bằng chứng; bao đường dưới xe, loại vỉa hè và ca-pô. CR-HaiDang-02.                                                 |
| EC-02 | c04 / f01 / traffic_sign 0                    | Hộp bao banner quảng cáo đỏ ở dải phân cách; biển tam giác cảnh báo bên phải lại chưa có hộp. Có cả nhãn thừa và nhãn thiếu trong cùng frame. | A - gán sai/bỏ sót            | Xoá nhãn banner, bổ sung biển cảnh báo và nhóm biển đúng; kiểm lại các frame biển xuất hiện. CR-HaiDang-01.                                                        |
| EC-03 | c06 / f01 / traffic_sign 0                    | Bảng “GUTA CAFE” bị nhận thành biển giao thông dù là bảng thương mại.                                                                         | A - sai đối tượng             | Loại nhãn bảng quán; rà các bảng cửa hàng tương tự theo chức năng giao thông. CR-HaiDang-01.                                                                       |
| EC-04 | c02 / f11 / traffic_light 0-5, traffic_sign 8 | Các hộp đèn gộp cả màn hình countdown; track biển 8 bao bảng thương mại. Hai bản ann1/ann2 cùng giữ lỗi từ prelabel.                          | A - sai phạm vi/đối tượng     | Giữ cụm đèn thật, chỉnh hộp loại countdown theo v0; loại biển thương mại. Không coi hai bản cùng sai là đồng thuận người. CR-HaiDang-01.                           |
| EC-05 | c05 / f11 / drivable 0                        | Polygon trong XML export co lại và giao chéo, không phủ đủ đường; khác hình mask preview từng frame.                                          | A - sai hình học              | Kiểm export trên cả 20 frame, ổn định thứ tự đỉnh và bổ sung keyframe khi cần. Chưa coi preview đẹp là nhãn cuối đạt. CR-HaiDang-03.                               |
| EC-06 | c07 / f11 / traffic_light 4                   | Biển cấm có hình ô tô bị gán lớp traffic_light; cả hai bản overlap có cùng lỗi.                                                               | A - sai lớp                   | Sửa thành traffic_sign, kiểm sign_group=prohibitory và vòng đời track. CR-HaiDang-01.                                                                              |
| EC-07 | c09 / f20 / lane 2, drivable 1                | Mưa và xe che vạch khiến lane chỉ còn đoạn ngắn, khó xác định phần nối; polygon drivable cũng biến dạng.                                      | C - cảnh khó/che khuất        | Không suy đoán đoạn vạch thiếu hoặc kết luận ID switch từ một frame; kiểm chuỗi, dùng unknown khi chưa đọc được và vẽ lại drivable theo bằng chứng. CR-HaiDang-02. |
| EC-08 | c05 / f01-f20                                 | Camera nhìn nghiêng về cửa hàng, chưa đáp ứng rõ yêu cầu nhìn trước, dù vẫn thấy mặt đường.                                                   | D - điều kiện dữ liệu         | Nhờ coach xác nhận chấp nhận hay loại clip; không tự đánh dấu đạt góc máy/an toàn và không thu thêm clip sau checkpoint. CR-HaiDang-03.                            |

Bảng trên lưu các ca trước đợt sửa. EC-01, EC-03 và phần hình học của EC-05 đã được xử lý theo hai tiêu chí; EC-02/04/07 mới xử lý phần biển sai hoặc drivable, các phần khác còn cần kiểm. EC-06 và EC-08 chưa thuộc phạm vi sửa này. Người review đối chiếu bản trước/sau trước khi chốt. Số frame tính từ 1. Loại A chỉ mô tả lỗi nhãn, không quy lỗi cho một thành viên cụ thể khi chưa có lịch sử gán độc lập. Báo cáo nộp không đính kèm ảnh theo yêu cầu của coach.

### Ba form đề xuất lưu local

Ba form được trình bày đầy đủ dưới đây để coach đọc ngay trong một báo cáo. Bản riêng lưu trong `forms/`. Cả ba đang là **bản dự thảo local, chưa có xác nhận gửi form lớp hoặc quyết định coach**; guideline v1 vẫn là dự thảo và changelog ghi Applied=No.

#### Form 1 - CR-HaiDang-01: Phân biệt biển giao thông và biển thương mại

- **Nhóm / người đề xuất:** HaiDang / Nguyễn Hải Đăng.
- **Bằng chứng cần đối chiếu:** c04 f01, traffic_sign track 0 bao banner quảng cáo đỏ; c06 f01, track 0 bao bảng GUTA CAFE; c10 f11, track 0 bao billboard. Liên quan EC-02, EC-03 và phần biển thương mại của EC-04.
- **Quy tắc hiện tại:** v0 gán traffic_sign bằng box mặt biển và thuộc tính sign_group; chưa có ví dụ đối chứng bảng quảng cáo trong dữ liệu nhóm.
- **Vấn đề:** nhóm phản hồi mô hình nhận bảng thương mại thành traffic_sign. Hình chữ nhật hoặc chữ trên bảng chưa đủ xác định đó là biển giao thông.
- **Quy tắc đề xuất:** chỉ gán biển có chức năng cấm, cảnh báo, hiệu lệnh, chỉ dẫn hoặc biển phụ giao thông. Loại bảng tên quán, dịch vụ và quảng cáo. Với biển giao thông thật nhưng chưa đọc được nhóm, dùng unknown và ghi ca khó; không dùng unknown để giữ một bảng thương mại đã xác định rõ.
- **Ảnh hưởng tới nhãn:** rà 19 track traffic_sign prelabel, ưu tiên c04/c06/c10. Người review quyết định sửa, xoá hoặc giữ từng đối tượng và kiểm vòng đời track; không xoá hàng loạt theo clip.
- **Trạng thái:** dự thảo local, chờ người review xác nhận bằng chứng và gửi coach; chưa áp dụng quy tắc mới.
- **Coach note:** chưa có quyết định.

#### Form 2 - CR-HaiDang-02: Độ kín và độ phủ vùng drivable

- **Nhóm / người đề xuất:** HaiDang / Nguyễn Tuấn Hưng.
- **Bằng chứng cần đối chiếu:** c02 f11, drivable track 9 bỏ đường dưới xe và bao nắp ca-pô; c05 f11, track 0 và c09 f20, track 1 có polygon biến dạng, không phủ đủ vùng đường. Liên quan EC-01, EC-05 và phần drivable của EC-07.
- **Quy tắc hiện tại:** v0 dùng polygon kín cho drivable, gồm phần đường dưới xe, giới hạn bởi bó vỉa/rào/dải phân cách; loại vỉa hè và nắp ca-pô.
- **Vấn đề:** phản hồi của nhóm là “drivable chưa kín/chưa phủ hết vùng đường”. Các polygon bám silhouette xe hoặc co/giao chéo có thể bỏ mất phần mặt đường cần gán.
- **Quy tắc đề xuất:** kiểm polygon khép kín và phủ đủ bề mặt đường theo guideline. Nối vùng đường dưới xe dựa trên ranh giới có bằng chứng, không khoét quanh từng xe; loại vỉa hè và nắp ca-pô, dùng occluded theo v0. Bổ sung ví dụ độ phủ đạt/chưa đạt và kiểm đủ 20 frame sau sửa.
- **Ảnh hưởng tới nhãn:** rà 10 track drivable prelabel trên 200 frame. Người review chỉnh phạm vi và các frame lệch; giữ bản trước/sau để đối chiếu. Nội dung chủ yếu làm rõ cách áp dụng v0.
- **Trạng thái:** dự thảo local, chờ người review xác nhận bằng chứng và gửi coach; chưa áp dụng quy tắc mới.
- **Coach note:** chưa có quyết định.

#### Form 3 - CR-HaiDang-03: Kiểm polygon sau nội suy và import

- **Nhóm / người đề xuất:** HaiDang / Đặng Minh Quân.
- **Bằng chứng cần đối chiếu:** c05 f11, drivable track 0; c07 f11, track 2; c09 f20, track 1. Các vị trí cần kiểm có polygon co/giao chéo trong XML export, khác hình mask preview. Liên quan EC-05 và kiểm tra hình học ở EC-07.
- **Quy tắc hiện tại:** v0 yêu cầu dùng keyframe/nội suy ổn định và sửa frame lệch; chưa quy định rõ bước đối chiếu preview với XML đã import.
- **Vấn đề:** pipeline xuất keyframe thưa mỗi 4 frame trong khi contour có thể đổi số/thứ tự đỉnh. Đây là giả thuyết nguyên nhân gây biến dạng, cần kiểm chứng; preview mask từng frame không đủ xác nhận nhãn cuối đúng.
- **Quy tắc đề xuất:** người review kiểm export sau import trên cả 20 frame. Chỉ nội suy polygon khi đỉnh tương ứng; nếu không giữ được tương ứng, bổ sung keyframe hoặc vẽ lại contour ổn định. Polygon tự giao, co sụp hoặc mất vùng đường phải sửa trước khi chốt.
- **Ảnh hưởng tới nhãn:** rà 10 track drivable và các lane có hình gãy; lưu bản trước/sau. Script hỗ trợ phát hiện ứng viên và xuất hình đối chiếu; người review xác nhận lỗi và kết quả sửa.
- **Trạng thái:** dự thảo local, chờ người review xác nhận bằng chứng và gửi coach; chưa áp dụng quy tắc mới.
- **Coach note:** chưa có quyết định.

## Task 6 - QC và quyết định

Phiếu rà soát **trước đợt điều chỉnh XML** gồm **60 nhãn-frame duy nhất**, **31 track**, cả **8 clip riêng**, tại frame 1/11/20. Mỗi hàng có clip, frame, lớp, track ID, mã lỗi đề xuất, mức, ghi chú và export nguồn để người review đối chiếu.

**Trạng thái xác nhận:** chưa có biên bản xác nhận người review đã kiểm toàn bộ 60 nhãn. Bảng dưới là tổng hợp sơ bộ của bản trước sửa, cần đối chiếu lại với XML hiện tại và xác nhận từng mục; chưa dùng để tuyên bố QC thủ công đã hoàn tất. Sau khi kiểm hình ảnh và các frame liên quan, người review chốt mã/mức lỗi, tính lại tỷ lệ rồi quyết định xử lý.

| Tổng hợp sơ bộ cần người review xác nhận |     Số |
| ---------------------------------------- | -----: |
| Nhãn-frame trong phiếu                   |     60 |
| Mục được gợi ý mức nặng                  |     13 |
| Mục được gợi ý mức chính                 |     44 |
| Tỷ lệ mục gợi ý mức chính                | 73.33% |
| Mục được gợi ý mức nhẹ                   |      0 |
| Mục chưa có cờ lỗi rõ                    |      3 |

Các số 13/44/73.33% mô tả phiếu trước sửa, không phải tỷ lệ lỗi của bản XML đã điều chỉnh. Cần QC lại để chốt số sau sửa. Không suy rộng 73.33% thành tỷ lệ toàn bộ 200 frame: mẫu ưu tiên hình học/ca khó và nhiều frame thuộc cùng track. Khi xác nhận, mỗi nhãn chỉ tính một lần theo mức cao nhất. Bảng QC1 Day 11 mà HTML giữ lại được dùng làm tham chiếu: vạch vẽ nhầm vật khác là QC1-03 mức nặng; phạm vi lane QC1-04, vùng lái QC1-07, đèn QC1-08, nhóm biển QC1-09, biển thừa/thiếu QC1-10. REVIEW-\* chỉ là cột review_category mô tả. Chưa có toàn bộ định nghĩa QC2-13...20.

QCD-25: đã xác minh metadata CC 10/10, còn xác nhận điều kiện góc máy/an toàn. QCD-26: ảnh nguồn, ảnh review và các crop minh chứng giữ local; báo cáo nộp không đính kèm ảnh. QCD-27: đủ count/width/name/order, 0 trùng byte; đối chiếu chuỗi 5 fps của raw khớp 10/10.

Quy tắc HTML: nếu người review xác nhận có từ 1 lỗi nặng hoặc tỷ lệ lỗi chính vượt 5%, quyết định là **Rework**. Với tổng hợp sơ bộ 13 mục mức nặng và 44/60 = 73.33% mức chính, hướng xử lý đề xuất là Rework. Kết luận QC cuối cùng chờ người review xác nhận; phê duyệt CR thuộc coach. Memo dự thảo reports/decision.md có đúng 5 dòng; qa/decision.md đồng bộ.
