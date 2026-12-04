# Quality Assurance Files

## `qc2_sheet.csv`

Tệp CSV này dùng tên cột cố định để tương thích với quy trình/script kiểm tra; giữ nguyên tên cột khi nhập dữ liệu.

| Column | Meaning |
|---|---|
| `label_id` | Mã nhãn được kiểm tra |
| `clip` | Mã clip |
| `frame` | Số frame |
| `class` | Lớp nhãn |
| `code` | Mã lỗi QC, ví dụ `QCV-21` hoặc `QCD-27` |
| `severity` | Mức độ lỗi |
| `note` | Mô tả lỗi hoặc ghi chú kiểm tra |

Mỗi dòng dữ liệu là một nhãn được kiểm tra. Cần có ít nhất 60 nhãn trước khi đưa ra quyết định chất lượng.

## Related Files

- `QC_CODES.md`: danh sách mã lỗi và quy tắc quyết định.
- `qc2_sheet.csv`: kết quả kiểm tra mẫu.
- `decision.md`: biên bản 5 dòng, gồm số liệu và quyết định cuối.

Chưa điền kết quả hoặc không đủ bằng chứng thì ghi rõ trạng thái chờ; không tự điền số liệu giả.
