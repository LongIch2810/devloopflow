> Ghi đầy đủ, không tóm tắt, không cắt bớt, không bịa. Thiếu nguồn thì ghi CHƯA CÓ NGUỒN và hỏi user.

# Kiểm AC report <id> — vòng <n>

## Kết luận
PASS | FAIL

- Ngày:
- Plan đối chiếu: `.devloopflow/approved/<id>.md`
- Spec đối chiếu: `.devloopflow/specs/<id>.md` (hoặc "Không có spec")

## Tài liệu nguồn đã đối chiếu
- `<path>`

## Môi trường
- Lệnh chạy app:
- URL/port:

## Kết quả test
- Lệnh:
- Output thật (hoặc path file log đầy đủ):

## Coverage
- Lệnh:
- Output thật (hoặc path file):

## Đã đối chiếu errors
- <danh sách file .devloopflow/errors/>

## Bảng đối chiếu (MỌI AC trong plan, không bỏ AC nào)
| AC | Cách kiểm | Lệnh/bước đã chạy | Kết quả thật (nguyên văn hoặc path bằng chứng) | Mong đợi theo plan | Quy định trong tài liệu (nguyên văn + path:dòng) | Kết luận (Đúng / Sai / Lệch tài liệu / Tài liệu không quy định) | Ghi chú chỗ lệch |
|----|-----------|-------------------|-----------------------------------------------|--------------------|--------------------------------------------------|----------------------------------------------------------------|------------------|

## Đối chiếu spec (cấp tính năng; "Không áp dụng: không có spec" nếu không có spec)
| Mục của spec (nguyên văn) | Loại (mục tiêu / phi mục tiêu / phản mục tiêu / ràng buộc) | AC hoặc bước đã chạy | Kết quả thật (nguyên văn hoặc path bằng chứng) | Kết luận (Đúng / Sai / Lệch tài liệu / Tài liệu không quy định) |
|---|---|---|---|---|

## FAIL / bug (mỗi FAIL cũng được lưu vào sổ `fails.md`)
- V<vòng>-<n>:
  - Bước tái hiện:
  - Kỳ vọng:
  - Thực tế:
  - Path bằng chứng:
  - Test tái hiện đề xuất: <tên test> | input: <...> | kết quả mong đợi: <...>

## Lệch tài liệu
- <AC>: Plan nói (nguyên văn): "..." | Tài liệu nói (nguyên văn, path:dòng): "..."
- (hoặc) Không có

## Đánh giá test
- ...

## Exploratory
- Đã thử gì → kết quả thật (gồm 1 case cho mỗi lỗi cũ liên quan):

## Đề xuất
- ...
