---
name: fix-verify
description: Sửa các FAIL còn mở của verify-ac - đọc sổ FAIL .devloopflow/verify/<id>/fails.md, giao MỘT lần subagent tdd sửa các FAIL loại "Sai" bằng TDD (test tái hiện đỏ trước), ghi errors/, điền sổ FAIL, rồi tự kiểm lại bằng verify-ac đúng một lần (chỉ các mục vừa sửa) và dừng; muốn bỏ kiểm lại thì thêm `không kiểm lại`. FAIL loại Lệch tài liệu, Môi trường, Không có chứng cứ không tự sửa mà báo user. Dùng khi verify-ac báo FAIL (task blocked ở bước 9). Fix the open FAILs recorded by verify-ac.
argument-hint: "<id task> [V1-1 V1-2 ...] [không kiểm lại]"
---

# fix-verify

Input: `$ARGUMENTS`: `<id task>` (bắt buộc; bỏ trống thì dùng task `blocked` ở bước 9), danh sách id FAIL cần sửa (mặc định: mọi mục trạng thái `mở`), và từ khóa `không kiểm lại` nếu chỉ muốn sửa rồi dừng. MẶC ĐỊNH sau khi sửa và agent chính kiểm đạt (bước 4), skill chạy `verify-ac` đúng MỘT lần cho các mục vừa sửa (bước 8), để bạn không phải gọi tiếp lệnh thứ hai.

Bước 0: đọc `../conventions/SKILL.md` (quy tắc ghi chép, "Không tuyên bố khi chưa kiểm chứng") và `.devloopflow/devloopflow.md` (nếu có). Agent chính KHÔNG tự viết code production; việc sửa do subagent `tdd` làm.

## Điều kiện
- Có sổ FAIL `.devloopflow/verify/<id>/fails.md` do `ac-verifier` tạo (xem `../verify-ac/templates/fails.md`). Chưa có thì dừng: chạy `/devloopflow:verify-ac` trước.
- Có ít nhất một mục trạng thái `mở`. Không có thì báo user "không còn FAIL mở" và dừng.
- Skill này chỉ SỬA FAIL; việc xác nhận PASS là của `verify-ac` (chỉ `ac-verifier` được đổi trạng thái sang `đã PASS`, kèm bằng chứng chạy lại, hoặc sang `huỷ do đổi plan/spec` khi AC đã bị bỏ trong bản duyệt mới).

## Phân loại FAIL (cột "Loại" trong `fails.md`)
| Loại | Xử lý |
|---|---|
| **Sai** (kết quả thật không khớp plan) | Sửa bằng `tdd` (xem dưới) |
| **errors/ thiếu** (finding đã sửa nhưng chưa có file `errors/`) | Agent chính ghi bằng skill `../record-error/SKILL.md`, không cần `tdd` |
| **Lệch tài liệu** (plan khác tài liệu dự án) | KHÔNG sửa. Báo user quyết: đổi plan hay đổi tài liệu (qua quy trình duyệt ở bước 4 của `run`), vì không ai được tự chọn bên nào đúng |
| **Không có chứng cứ** | KHÔNG sửa code. Cần chạy lại `verify-ac` để có bằng chứng; báo user |
| **Môi trường** (không chạy được app) | KHÔNG tự sửa. Báo user nguyên nhân từ bằng chứng; sửa môi trường là việc của user |
| **Spec** (mục tiêu của spec không có AC, làm thừa ngoài phi mục tiêu, ràng buộc không đạt) | KHÔNG tự sửa bằng `tdd`. Báo user quyết: thêm hoặc đổi AC/spec qua quy trình duyệt (plan hoặc spec đổi thì duyệt lại, ghi Changelog), hoặc bỏ phần làm thừa (user chọn bỏ thì giao `tdd` một lần như loại "Sai") |

## Các bước
1. **Đọc**: `fails.md` (các mục `mở` được chọn), plan đã duyệt `.devloopflow/approved/<id>.md`, task file, `.devloopflow/errors/INDEX.md`. Mở file chi tiết của các lỗi cũ liên quan (module, lớp, loại việc trùng).
2. **Phân loại** theo bảng trên. Mục không sửa được: liệt kê lý do cho user ở bước 7, không bỏ qua và không coi là xong.
3. **Giao MỘT lần subagent `tdd`** cho TẤT CẢ FAIL loại "Sai" (không giao từng mục). `tdd` là vai trò, không phải agent đã đăng ký: dùng cách gọi theo nền tảng trong `../conventions/references/nen-tang.md` (Claude Code: `subagent_type: "general-purpose"`, `model: "sonnet"`; Codex: `spawn_agent` với `fork_turns: "none"`, model dòng mạnh (`sol`) — model ID thật của dòng đó trong phiên, xem `../conventions/references/codex.md` — `reasoning_effort: "medium"`; OpenCode: công cụ `subagent` với `agent: "dlf-tdd"` (chưa cấu hình: `general`), model theo agent đã cấu hình, xem `../conventions/references/opencode.md`; DeepSeek: `../conventions/references/deepseek.md`). Prompt = nội dung `../tdd-task/role.md` (bỏ frontmatter) + đầu vào bên dưới:
   - Truyền nguyên văn, không rút gọn, không kèm lập luận của agent chính: từng FAIL (id `V<lần>-<k>`, AC, kỳ vọng theo plan, tài liệu nguồn, thực tế, bước tái hiện, "Test tái hiện đề xuất", path bằng chứng trong `evidence/`), path plan, path task file, lệnh test/lint/typecheck/build (gồm lệnh chạy TOÀN BỘ test), path các file `errors/` liên quan + `INDEX.md`, path `.devloopflow/devloopflow.md` (nếu có: lệnh kiểm, cách viết test, chỗ rủi ro), path `.devloopflow/MEMORY.md` (nếu có).
   - Đường dẫn tài liệu truyền cho `tdd` (tuyệt đối): `../tdd-task/references/tdd.md` và `../tdd-task/references/writing-good-tests.md`. Vai trò và cách giao: `../tdd-task/role.md`, `../conventions/references/nen-tang.md`.
   - `tdd` sửa theo chu trình sửa lỗi của TDD: mỗi FAIL một test tái hiện gắn id (`[V1-1]`), chạy thấy FAIL đúng lý do FAIL mô tả, rồi mới sửa tối thiểu, rồi chạy TOÀN BỘ test, lint, typecheck, build, rồi refactor. Không sửa, xoá, skip test cũ; không đổi plan hay AC.
4. **Agent chính kiểm** (không tin report của `tdd`): theo mục "Agent chính kiểm sau mỗi sub-task" trong `../tdd-task/SKILL.md` (report phải có output Red/Green nguyên văn cho từng FAIL; tự chạy lại test và toàn bộ test dự án và build; đọc test theo `writing-good-tests.md`). Thiếu thì gửi lại `tdd`.
5. **Ghi `errors/`** bằng `../record-error/SKILL.md` cho từng FAIL đã sửa (sau khi test xanh). Điền ô "Ai sửa, file đã sửa, file `.devloopflow/errors/`" của từng mục trong `fails.md`. KHÔNG đổi trạng thái `mở` thành `đã PASS`: chỉ `verify-ac` làm được sau khi chạy lại có bằng chứng.
6. **Cập nhật task**: ghi vào "Lịch sử kiểm AC" của task các FAIL đã sửa (id, test tái hiện, file đã sửa, path `errors/`); task vẫn `status: blocked` cho tới khi `verify-ac` xác nhận PASS.
7. **Báo user trong phiên** (theo "Không tuyên bố khi chưa kiểm chứng": nói đúng cái đã kiểm): FAIL nào đã sửa (kèm output test/build), FAIL nào KHÔNG sửa và vì sao, "bản sửa mới được kiểm bằng test và build, chưa kiểm bằng app thật", và kết quả lần kiểm lại (hoặc, khi `không kiểm lại`, bước tiếp theo `/devloopflow:verify-ac <id>`, mặc định chạy lại các mục `mở`).
8. **Kiểm lại (mặc định; bỏ khi có từ khóa `không kiểm lại`)**: sau khi bước 4 đạt, gọi `../verify-ac/SKILL.md` đúng MỘT lần, chỉ cho các mục vừa sửa (chế độ chạy lại; AC không chạy lại phải ghi rõ trong report). Mọi AC đó PASS (và `fails.md` không còn mục `mở`) thì đặt task `in_progress`, "Bước hiện tại": 10 (task `mode: đầy đủ`) hoặc 9 (task `mode: nhỏ`, số bước của `small-task`), báo user và đề nghị `/devloopflow:resume <id>` để đóng task (bước 10 của `run` hoặc bước 9 của `small-task`). Còn FAIL thì DỪNG và trình user, không chạy lần thứ hai, không tự lặp. Có từ khóa `không kiểm lại` thì chỉ báo bước tiếp theo là `/devloopflow:verify-ac <id>`.

## DỪNG (báo user, không tự quyết)
- Report `tdd` trạng thái DỪNG: plan sai hoặc mâu thuẫn, phải sửa/xoá/skip test cũ, test tái hiện xanh ngay (không kết luận FAIL của `ac-verifier` là sai, báo kèm test, input và output thật), không chạy được test/build, cần quyết định ngoài plan.
- `tdd` ghi "Dấu hiệu thiết kế sai: có" (mỗi bản sửa lộ vấn đề mới ở chỗ khác, cần refactor lớn hơn phạm vi FAIL): trình user hỏi "thiết kế hoặc plan này còn đúng không, hay đang vá triệu chứng?" trước khi sửa tiếp.
- FAIL loại Lệch tài liệu, Môi trường, Không có chứng cứ (xem bảng phân loại).

## Không có vòng lặp
Một lần sửa, một lần kiểm của agent chính, rồi dừng. Không có 5 vòng sửa, không leo thang model, không review sau khi sửa. Muốn sửa tiếp thì user gọi lại skill này sau lần `verify-ac` kế tiếp.

## Bất biến
- Không bịa; mọi fact lấy từ `fails.md`, plan, bằng chứng, output lệnh đã chạy thật.
- Không đổi plan, AC, `.devloopflow/approved/`; muốn đổi thì qua quy trình duyệt ở bước 4 của `run`.
- Không đổi trạng thái FAIL sang `đã PASS` hay `huỷ do đổi plan/spec`; không xoá mục trong `fails.md`.
- Không đụng git (không branch, commit, push).
- Chỉ subagent `tdd` được sửa code và test của dự án.
