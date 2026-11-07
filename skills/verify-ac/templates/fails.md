# Sổ FAIL của task <id>
<!-- Do ac-verifier tạo và cập nhật sau MỖI lần chạy verify-ac, nằm ở .devloopflow/verify/<id>/fails.md. Mục đích: lưu mọi FAIL để làm việc sau (user hoặc agent chính đọc lại khi tiếp tục task). Chỉ thêm, không xoá mục cũ. File này được commit nên chỉ ghi tóm tắt và trích đoạn ngắn không nhạy cảm, TUYỆT ĐỐI không ghi secret/token/PII; bằng chứng thô nằm ở evidence/ (bị .gitignore chặn). -->

- Task: <id>
- Cập nhật lần cuối: <YYYY-MM-DD> (sau lần verify-ac thứ <n>)
- Điều kiện đóng task: không còn mục trạng thái `mở` (mục `huỷ do đổi plan/spec` không tính) và kết quả mới nhất của mọi AC còn trong plan đã duyệt là PASS.

## Tổng hợp
| Id | AC | Loại | Trạng thái | Phát hiện ở lần | PASS ở lần | Report | Bằng chứng |
|---|---|---|---|---|---|---|---|
| V1-1 | AC-3 | Sai | mở | 1 | | report-1.md | evidence/r1-AC3-<mo-ta>.<ext> |

- Loại: Sai | Spec | Lệch tài liệu | Không có chứng cứ | Môi trường | errors/ thiếu
- Trạng thái: `mở` (chưa sửa, hoặc đã sửa nhưng chưa chạy lại) | `đã PASS` (lần chạy lại cho thấy PASS, có bằng chứng) | `huỷ do đổi plan/spec` (AC hoặc mục spec của FAIL này đã bị bỏ trong bản plan/spec user duyệt lại, có dòng Changelog ghi sự duyệt đó; chỉ `ac-verifier` đặt)

## Chi tiết từng FAIL

### <id FAIL, ví dụ V1-1> — AC-<n>
- Phát hiện ở lần: <n> (report: `.devloopflow/verify/<id>/report-<n>.md`)
- Kỳ vọng theo plan (nguyên văn): ...
- Tài liệu nguồn (nguyên văn, path:dòng): ...
- Thực tế (nguyên văn hoặc path bằng chứng): ...
- Bước tái hiện: ...
- Test tái hiện đề xuất: <tên test> | input: <...> | kết quả mong đợi: <...>
- Trạng thái: mở | đã PASS | huỷ do đổi plan/spec
- Lịch sử trạng thái (chỉ thêm): <ngày> — lần <n> — <FAIL | PASS> — <path bằng chứng>
- Lý do huỷ (chỉ khi `huỷ do đổi plan/spec`): AC hoặc mục spec nào đã bị bỏ trong bản duyệt mới; dẫn nguyên văn dòng Changelog của `.devloopflow/approved/<id>.md` hoặc `.devloopflow/specs/<id>.md` ghi user duyệt: ...
- Ai sửa, file đã sửa, file `.devloopflow/errors/` (agent chính hoặc user điền sau khi sửa; ac-verifier không điền mục này): ...
