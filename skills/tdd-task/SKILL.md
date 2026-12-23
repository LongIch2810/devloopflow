---
name: tdd-task
description: Làm một sub-task, hoặc fix lỗi/finding review-kiểm AC, bằng Test-Driven Development đúng kỷ luật superpowers (không code production khi chưa có test đỏ; Red → Verify Red → Green → Verify Green → Refactor) qua subagent tdd, agent chính tự chạy lại test để kiểm. Có bug thì viết test tái hiện đỏ trước, không bao giờ sửa lỗi khi chưa có test. Dùng rời khi đã có yêu cầu và AC cụ thể; cũng là bước 6 của /devloopflow:run. TDD one sub-task with a subagent.
argument-hint: "<id sub-task | mô tả + AC>"
---

# tdd-task

Trên Codex, gọi `tdd` bằng `spawn_agent` với `fork_turns: "none"`, model dòng vừa (`terra`), `reasoning_effort: "high"`; vòng sửa 4–5 dùng dòng mạnh (`sol`). Chọn model ID thật của đúng dòng đó trong danh sách model của phiên: `../conventions/references/codex.md`.

Trên Claude Code, gọi `tdd` bằng Agent tool với `subagent_type: "general-purpose"` và `model: "sonnet"`; vòng sửa 4–5 dùng `model: "opus"`. Luôn truyền `model`, không để kế thừa model phiên.

Trên OpenCode, gọi `tdd` bằng công cụ `subagent` với `agent: "dlf-tdd"` (chưa cấu hình: `general`), `prompt` = nội dung `role.md` + đầu vào; vòng sửa 4–5 dùng agent mức mạnh (`dlf-tdd-strong`). Model chọn trong cấu hình agent: `../conventions/references/opencode.md`. Dùng DeepSeek: dùng dòng `flash` (bản mới nhất), effort theo mức (nhỏ `low`, vừa `high`, mạnh `max`) theo `../conventions/references/deepseek.md`.

Input: `$ARGUMENTS`.

Bước 0: đọc `../conventions/SKILL.md` và `.devloopflow/devloopflow.md` (nếu có). Agent chính KHÔNG tự viết code production.

Kỷ luật TDD của skill này chuyển thể từ skill `test-driven-development` và `writing-good-tests` của superpowers (giấy phép MIT).

## Luật sắt
```
KHÔNG CÓ CODE PRODUCTION NẾU CHƯA CÓ MỘT TEST ĐỎ TRƯỚC
```
Viết code trước test thì xoá code đó và làm lại từ test. Không giữ làm "tham khảo". Chưa thấy test fail thì chưa biết test có kiểm đúng thứ cần kiểm.

## Điều kiện
- Trong flow `run`: plan đã được user duyệt (không code khi chưa duyệt).
- Dùng rời: cần mô tả việc + danh sách AC đo được (input mẫu → expected) + lệnh test. Thiếu AC (và không có finding/lỗi nguyên văn để sửa) thì hỏi user, không bịa. Không có plan/task file thì dùng "Chế độ dùng rời" trong `role.md`.

## Các bước
- Agent chính gọi subagent `tdd` cho MỖI sub-task (theo thứ tự `depends_on`). Hợp đồng gọi, đầu vào và đầu ra: `references/tdd.md`. Agent chính không tự viết code production.
- Áp dụng cho CẢ code mới của từng sub-task LẪN việc fix lỗi (finding của code-reviewer/ac-verifier ở bước 8, 9; lỗi user báo khi dùng rời): có bug thì viết test tái hiện đỏ trước rồi mới sửa. Không bao giờ sửa lỗi khi chưa có test.
- Với MỖI AC, subagent `tdd` làm đủ 5 bước, không bỏ bước nào:
  1. **RED**: viết MỘT test tối thiểu cho MỘT hành vi (code thật, mock chỉ khi không tránh được; expected tính tay, lấy từ plan).
  2. **Xác minh RED** (bắt buộc): chạy, xác nhận test FAIL (không phải error), message đúng như mong đợi, fail vì thiếu hành vi. Test pass ngay thì đang test hành vi đã có: sửa test.
  3. **GREEN**: code tối thiểu cho test pass, không thêm gì ngoài test.
  4. **Xác minh GREEN** (bắt buộc): test pass, TOÀN BỘ test dự án pass, output sạch. Test đỏ nào cũng phải báo tên, kể cả không do mình gây ra.
  5. **REFACTOR**: chỉ khi đã xanh; không thêm hành vi; chạy lại test.
- Sửa lỗi (finding review/kiểm AC, lỗi user báo): mỗi lỗi/finding một test tái hiện riêng (tên gắn id, ví dụ `[R1-2]`, `[V1-1]`, `[B-1]`); RED: chạy thấy FAIL đúng lý do lỗi mô tả; GREEN: sửa tối thiểu; chạy lại test tái hiện rồi TOÀN BỘ test; REFACTOR. Test tái hiện xanh ngay thì DỪNG, không sửa code, không tự kết luận finding sai (báo user). Ngoại lệ: finding KHÔNG đổi hành vi (đặt tên, style, trùng lặp, code chết) thì không có test đỏ để viết, sửa là refactor dưới test xanh (theo `references/tdd.md` mục "Fix lỗi"); finding về tài liệu ghi "không áp dụng" cho test tái hiện và nêu lệnh kiểm thay thế.
- Cuối sub-task: kiểm đột biến (với mỗi đột biến thực tế của code production phải có ít nhất 1 test fail) và checklist trong `role.md`.

TRƯỚC khi viết test của mỗi sub-task (subagent `tdd` làm):
- Đọc lại mục "Lỗi cũ liên quan" của sub-task trong plan, mở lại các file `.devloopflow/errors/` được dẫn.
- Sub-task đụng module/lớp mới chưa có trong plan → đọc lại `.devloopflow/errors/INDEX.md`, mở thêm file liên quan; đọc cả mục liên quan trong `.devloopflow/MEMORY.md` nếu có.
- Agent chính ghi vào task file "Đã đọc errors: <danh sách file>" cho sub-task này, lấy từ report của `tdd`.
- Test của sub-task phải phủ các quy tắc phòng tránh liên quan.

## Agent chính kiểm sau mỗi sub-task
- Report PHẢI có output Red (fail đúng lý do) và output Green nguyên văn cho TỪNG AC. Thiếu output Red của một AC = chưa chứng minh được TDD cho AC đó: gửi lại `tdd`.
- Report có mục "Code từng viết trước test và đã xoá" nếu `tdd` lỡ viết code trước; có dấu hiệu code có trước test (không có Red) thì gửi lại, yêu cầu xoá và làm lại.
- TỰ chạy lại test của sub-task VÀ toàn bộ test dự án (không chỉ tin report); mở test xem có vi phạm `references/writing-good-tests.md` không (assert vào mock, expected tính bằng chính code đang test, change detector, assert rỗng).
- Đạt thì tick plan active và cập nhật task file. Tick gồm: từng dòng `- [ ] ST-n.AC-k` của sub-task này (chỉ AC có Red và Green trong report; AC nào chưa đạt giữ `[ ]`), các dòng test viết trước và dòng Tiến độ. Chỉ sửa `[ ]` thành `[x]`, không đổi chữ khác của AC.
- Report trạng thái DỪNG (plan sai/thiếu hoặc hành vi đã có sẵn, phải sửa test cũ, test tái hiện xanh ngay, lỗi lặp lần 2, không chạy được test, cần quyết định ngoài plan, sub-task không test được mà plan không ghi ngoại lệ) → agent chính dừng và báo user, không tự quyết thay `tdd`.

## Tài liệu
- Đường dẫn tài liệu phải truyền cho subagent (tuyệt đối): `references/tdd.md` và `references/writing-good-tests.md` (cạnh file này).
- Vai trò và cách giao: `role.md`, `../conventions/references/nen-tang.md`.
- Fix finding của review: cũng đi qua skill này, theo các bước 1-7 trong mục "Code review" của `../review-code/SKILL.md`. Fix FAIL của kiểm AC: theo `../fix-verify/SKILL.md` (một lần, không vòng sửa, không review lại); ghi `.devloopflow/errors/` bằng skill `record-error` sau khi test xanh.
