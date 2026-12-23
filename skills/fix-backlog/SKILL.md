---
name: fix-backlog
description: Xử lý các lỗi nhẹ (Low, Very Low) đã được đưa vào .devloopflow/review/backlog.md (hoặc thư mục backlog/ khi đã phình) - chọn mục, kiểm lại mục còn áp dụng với code hiện tại, giao MỘT lần subagent tdd sửa bằng TDD (finding không đổi hành vi thì refactor dưới test xanh), ghi errors/, cập nhật trạng thái trong backlog. Chạy rời, sau khi task đã đóng. Fix deferred low-severity findings from the backlog.
argument-hint: "[B-1 B-3 ... | tất cả]"
---

# fix-backlog

Input: `$ARGUMENTS`: danh sách id mục backlog (`B-<n>`) hoặc `tất cả`. Không truyền gì thì liệt kê mục tồn đọng (`chờ xử lý` hoặc `sửa một phần`, đếm theo ô trạng thái như "Trạng thái và cách đếm tồn đọng" trong `../conventions/SKILL.md`; id, mức, `file:dòng`, tóm tắt) và hỏi user chọn mục nào, MỘT lượt. Không tự sửa cả backlog khi user chưa chọn.

Bước 0: đọc `../conventions/SKILL.md` (quy tắc ghi chép, "Không tuyên bố khi chưa kiểm chứng") và `.devloopflow/devloopflow.md` (nếu có: lệnh test/lint/typecheck/build). Agent chính KHÔNG tự viết code production; việc sửa do subagent `tdd` làm.

## Điều kiện
- Có `.devloopflow/review/backlog.md` (đã chuyển sang thư mục thì `backlog/INDEX.md`) (mẫu `../conventions/templates/backlog.md`, `backlog-index.md`, `backlog-item.md`; quy tắc tách thư mục: mục "Backlog lỗi nhẹ" của `../conventions/SKILL.md`) và ít nhất một mục tồn đọng (`chờ xử lý` hoặc `sửa một phần`). Không có thì báo user và dừng.
- Skill này chạy rời, không thuộc flow `run`, không cần task file và không đổi plan hay AC.

## Các bước
1. **Đọc** backlog theo "Cách đọc" của `../conventions/SKILL.md` (có `backlog/INDEX.md` thì đọc nó rồi chỉ mở `backlog/B-<n>.md` của mục được chọn; không thì đọc các mục được chọn trong `backlog.md`), `.devloopflow/errors/INDEX.md`, và mở file chi tiết của các lỗi cũ liên quan (module, lớp, loại việc trùng).
2. **Kiểm lại từng mục còn áp dụng không** (code có thể đã đổi từ lúc ghi): mở `file:dòng` của mục.
   - Còn đúng finding: giữ nguyên.
   - Đoạn code đã dời chỗ: tìm lại bằng Grep theo ký hiệu trong finding (không đoán), cập nhật `file:dòng` trong lịch sử của mục.
   - Finding không còn áp dụng (đã được sửa hoặc xoá bởi thay đổi khác): đổi trạng thái `bỏ`, lý do "không còn áp dụng" kèm `file:dòng` đã đọc làm bằng chứng; ghi lịch sử; cập nhật bảng "Tổng hợp" của `backlog.md`, hoặc nếu đã tách thư mục thì cập nhật file `B-<n>.md`, chuyển file sang `backlog/archive/` và bỏ dòng khỏi `INDEX.md`; báo user.
   - Không chắc: hỏi user, không tự quyết.
   - **Soát lại "Phạm vi ảnh hưởng khi sửa"** của từng mục với code hiện tại (Grep lại nơi gọi, mở lại test liệt kê): phạm vi đã lệch (thêm nơi gọi, test đổi tên/bị xoá, mức nâng lên Rộng) thì cập nhật vào lịch sử của mục và báo user; mục mức Rộng hoặc chạm API/schema thì hỏi user trước khi sửa.
3. **Giao MỘT lần subagent `tdd`** cho TẤT CẢ mục còn áp dụng (không giao từng mục). `tdd` là vai trò, không phải agent đã đăng ký: dùng cách gọi theo nền tảng trong `../conventions/references/nen-tang.md` (Claude Code: `subagent_type: "general-purpose"`, `model: "sonnet"`; Codex: `spawn_agent` với `fork_turns: "none"`, model dòng mạnh (`sol`) — model ID thật của dòng đó trong phiên, xem `../conventions/references/codex.md` — `reasoning_effort: "medium"`; OpenCode: công cụ `subagent` với `agent: "dlf-tdd"` (chưa cấu hình: `general`), model theo agent đã cấu hình, xem `../conventions/references/opencode.md`; DeepSeek: `../conventions/references/deepseek.md`). Prompt = nội dung `../tdd-task/role.md` (bỏ frontmatter) + đầu vào bên dưới:
   - Truyền nguyên văn, không rút gọn, không kèm lập luận của agent chính: từng mục (id `B-<n>`, id finding gốc, mức, `file:dòng`, finding, căn cứ và đề xuất sửa, test tái hiện đề xuất, "Phạm vi ảnh hưởng khi sửa" đã soát lại), lệnh test/lint/typecheck/build (gồm lệnh chạy TOÀN BỘ test), path các file `errors/` liên quan + `INDEX.md`, path `.devloopflow/devloopflow.md` (nếu có: lệnh kiểm, cách viết test, chỗ rủi ro), path `.devloopflow/MEMORY.md` (nếu có). Chưa có plan: phạm vi chỉ là finding, không sửa gì ngoài đó.
   - Đường dẫn tài liệu truyền cho `tdd` (tuyệt đối): `../tdd-task/references/tdd.md`, `../tdd-task/references/writing-good-tests.md`. Vai trò và cách giao: `../tdd-task/role.md`, `../conventions/references/nen-tang.md`.
   - `tdd` sửa theo chu trình sửa lỗi của TDD:
     - Finding có đổi hành vi (edge case nhỏ, xử lý lỗi, validate...): mỗi mục một test tái hiện gắn id (`[B-1]`), chạy thấy FAIL đúng lý do, rồi sửa tối thiểu, rồi chạy TOÀN BỘ test.
     - Mọi mục: chạy riêng và ghi kết quả từng test trong "test có thể bị ảnh hưởng" của mục; test đó đổi kết quả ngoài dự kiến thì báo DỪNG, không sửa test cho khớp.
     - Finding KHÔNG đổi hành vi (đặt tên, style, trùng lặp, code chết): không có test đỏ để viết. Sửa là refactor dưới test xanh: chạy test phủ đoạn đó TRƯỚC (xanh), sửa, chạy lại SAU (xanh); chưa có test phủ thì viết trước test đặc tả hành vi hiện tại (xanh ngay).
     - Finding về tài liệu: ghi "không áp dụng" cho test tái hiện và nêu lệnh kiểm thay thế.
     - Không sửa, xoá, skip test cũ để cho pass.
4. **Agent chính kiểm** (không tin report): theo mục "Agent chính kiểm sau mỗi sub-task" trong `../tdd-task/SKILL.md`; tự chạy lại test và TOÀN BỘ test dự án, lint, typecheck, build (bước 7 của `run`); đọc test theo `writing-good-tests.md`. Thiếu thì gửi lại `tdd`.
5. **Ghi `errors/`** bằng `../record-error/SKILL.md` cho từng mục đã sửa. Rồi cập nhật backlog: trạng thái `đã sửa` (chỉ khi sửa HẾT; sửa được một phần thì `sửa một phần` và ghi phần còn lại ở lịch sử, không ghi chữ thêm vào ô trạng thái), thêm dòng lịch sử (ngày, file đã sửa, tên test hoặc "không đổi hành vi + test bảo vệ", path file `errors/`); cập nhật bảng "Tổng hợp" của `backlog.md`, hoặc nếu đã tách thư mục thì cập nhật file `B-<n>.md`, chuyển file sang `backlog/archive/` và bỏ dòng khỏi `INDEX.md`. Kiểm ngưỡng tách thư mục sau khi cập nhật (xem `../conventions/SKILL.md`). Chỉ đổi `đã sửa` khi đã có bằng chứng test và build xanh.
6. **Báo user trong phiên**: mục nào đã sửa (kèm output test/build), mục nào đã bỏ vì không còn áp dụng, mục nào chưa sửa và vì sao, và nhắc: bản sửa chưa qua `code-reviewer` hay `verify-ac`; nếu mục chạm hành vi mà bạn cần chắc thì chạy lại `/devloopflow:verify-ac` cho task liên quan.

## DỪNG (báo user, không tự quyết)
- Report `tdd` trạng thái DỪNG: phải sửa/xoá/skip test cũ, test tái hiện xanh ngay (không kết luận finding là sai: báo kèm test, input, output thật), không chạy được test/build, cần quyết định ngoài phạm vi finding.
- `tdd` ghi "Dấu hiệu thiết kế sai: có": hỏi user trước khi sửa tiếp.
- Mục thực ra cần đổi plan hoặc AC (không phải lỗi nhẹ): báo user, không sửa.

## Không có vòng lặp
Một lần sửa, một lần kiểm của agent chính, rồi dừng. Không 5 vòng sửa, không leo thang model, không review sau khi sửa.

## Bất biến
- Không bịa; mọi fact lấy từ backlog (`backlog.md` hoặc `backlog/`), code đã đọc, output lệnh đã chạy thật.
- Không xoá mục hay file `B-<n>.md` của backlog; chỉ đổi trạng thái, ghi thêm lịch sử, hoặc chuyển sang `archive/`. Backlog được commit nên không ghi secret.
- Không đụng git (không branch, commit, push).
- Chỉ subagent `tdd` được sửa code và test của dự án.
