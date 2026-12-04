# Pre-label Report

## Pipeline and Models

- **Nguồn:** pipeline của nhóm, không dùng bộ dự phòng của coach.
- Grounding DINO base (`IDEA-Research/grounding-dino-base`) với prompt `traffic light`, `traffic sign`,
  `road` trên các frame 1/6/11/16.
- SAM2.1 hiera-small theo dõi đối tượng theo cả chiều xuôi và ngược của video.
- Đầu ra: hộp cho `traffic_light`/`traffic_sign`, polygon cho `drivable`.
- Với `lane`, bộ phát hiện sơn đường trắng/vàng tạo điểm gợi ý bên trong road mask, sau đó SAM theo dõi.
- Màu đèn suy ra từ HSV và được lọc theo giá trị xuất hiện nhiều nhất trong 5 frame; `line_color` cũng suy ra từ HSV.
- `sign_group` và `line_type` được đặt là `unknown`.
- Script: `personal/src/sam2_prelabel.py`.
- **Phạm vi chạy:** đủ 10 clip; tổng cộng 60 track và 1.030 hình học/keyframe trong các file XML.

## Exported Tracks by Clip and Class

| Clip | Traffic Lights | Traffic Signs | Drivable Areas | Lanes | Total Tracks |
|---|---:|---:|---:|---:|---:|
| c01 | 0 | 1 | 1 | 3 | 5 |
| c02 (overlap) | 6 | 3 | 1 | 0 | 10 |
| c03 | 0 | 1 | 1 | 1 | 3 |
| c04 | 0 | 1 | 1 | 4 | 6 |
| c05 | 1 | 0 | 1 | 1 | 3 |
| c06 | 2 | 1 | 1 | 2 | 6 |
| c07 (overlap) | 1 | 2 | 1 | 3 | 7 |
| c08 | 3 | 8 | 1 | 2 | 14 |
| c09 | 0 | 1 | 1 | 1 | 3 |
| c10 | 1 | 1 | 1 | 0 | 3 |
| **Tổng** | **14** | **19** | **10** | **17** | **60** |

## Annotator Review Results

Chưa có file export CVAT của annotator trong repo. Điền số liệu sau khi từng annotator rà soát pre-label
trên CVAT. Số track trong XML không phải số nhãn được chấp nhận và cũng không đại diện cho chất lượng.

| Class | Pre-label Tracks | Accepted | Edited | Deleted | Missed | Review Status |
|---|---:|---|---|---|---|---|
| `traffic_light` | 14 | Chờ rà soát | Chờ rà soát | Chờ rà soát | Chờ rà soát | Chưa rà soát |
| `traffic_sign` | 19 | Chờ rà soát | Chờ rà soát | Chờ rà soát | Chờ rà soát | Chưa rà soát |
| `drivable` | 10 | Chờ rà soát | Chờ rà soát | Chờ rà soát | Chờ rà soát | Chưa rà soát |
| `lane` | 17 | Chờ rà soát | Chờ rà soát | Chờ rà soát | Chờ rà soát | Chưa rà soát |
| **Tổng** | **60** | Chờ rà soát | Chờ rà soát | Chờ rà soát | Chờ rà soát | Chưa rà soát |

## Manual Review Targets

Đây là các vị trí cần xem thêm, **chưa phải số lượng bỏ sót đã xác nhận**:

1. **c10, frame 010 — vạch làn:** thấy dấu vạch trên đường nhưng pre-label c10 không có track `lane`.
2. **c03, frame 001 — vạch làn:** kiểm tra các vạch riêng biệt; clip hiện chỉ có một track `lane`.
3. **c02, frame 010 — vạch làn:** kiểm tra vạch mờ qua mưa, loá kính và xe che khuất; clip không có track `lane`.

Annotator cần quyết định từng trường hợp có đủ rõ theo guideline hay không, rồi ghi số bỏ sót/sửa/xoá đã xác nhận.
Không tính dấu sơn không rõ hoặc ngoài phạm vi là nhãn bị bỏ sót.

## Known Pipeline Risks

- Mask `drivable` có thể bám theo phần đường nhìn thấy quanh xe hoặc lấn vào capo. Chỉnh để vùng đường liên tục bên dưới xe và loại trừ capo.
- Màn hình đếm ngược có thể bị nhận nhầm thành `traffic_light`; chỉ giữ phần vỏ/tín hiệu đèn giao thông.
- Biển hiệu cửa hàng có thể bị nhận nhầm thành `traffic_sign`; chỉ giữ biển thuộc taxonomy Road v2.0.
- Vạch làn ban đêm hoặc mặt đường ướt có thể bị đứt đoạn, bỏ sót hoặc chỉ còn một đoạn ngắn.

## Round 1 Decision

**Chờ annotator rà soát.** Không dùng số track pre-label làm bằng chứng chất lượng nhãn. Hoàn tất mục này
sau khi có số liệu rà soát và file export CVAT.
