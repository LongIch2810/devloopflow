---
name: verify-ac
description: Kiểm AC bằng subagent ac-verifier context sạch - chạy test và app thật, đối chiếu chứng cứ từng AC với plan và tài liệu nguồn, ghi bằng chứng thô vào .devloopflow/verify/<id>/evidence/ (không lên git), tóm tắt vào report-<n>.md và fails.md (được commit), chạy một lần (FAIL thì dừng; chạy lại verify-ac riêng khi user gọi, mặc định các mục `mở` trong sổ FAIL `fails.md`). Dùng rời để nghiệm thu một tính năng; cũng là bước 9 của /devloopflow:run. Evidence-based AC verification.
argument-hint: "<id task | danh sách AC> (chạy lại: ghi thêm \"lại\" hoặc danh sách AC cần chạy lại)"
---

# verify-ac

Trên Claude Code, gọi `ac-verifier` bằng Agent tool với `subagent_type: "general-purpose"` và `model: "sonnet"` (luôn truyền `model`, không để kế thừa model phiên). Trên Codex: `spawn_agent` với `fork_turns: "none"`, `model: "gpt-6.1-sol"`, `reasoning_effort: "high"`.

Input: `$ARGUMENTS`.

Bước 0: đọc `../conventions/SKILL.md` và `.devloopflow/devloopflow.md` (nếu có). Đảm bảo `.devloopflow/.gitignore` có dòng `verify/*/evidence/` trước khi giao `ac-verifier` (`ac-verifier` chỉ ghi được trong `.devloopflow/verify/<id>/`; chưa có thì agent chính tạo từ `../conventions/templates/devloopflow-gitignore`).

Số bước (6, 7, 8, 9, 10) nhắc trong file này là số bước của flow `../run/SKILL.md`: bước 6 = skill `../tdd-task/SKILL.md`, bước 7 = chạy toàn bộ lint, typecheck, test và build (nếu có) của dự án, "Ghi lỗi (.devloopflow/errors/)" = skill `../record-error/SKILL.md`. Dùng rời thì thực hiện đúng các việc đó.

## Kiểm AC (chạy một lần; FAIL thì dừng, user sửa rồi gọi verify-ac chạy lại riêng)
- Gọi subagent `ac-verifier` theo `../conventions/references/nen-tang.md`. Trên Codex, gọi `spawn_agent` với `fork_turns: "none"`, `model: "gpt-6.1-sol"`, `reasoning_effort: "high"`; không bỏ trống model để kế thừa agent chính. Truyền thêm danh sách path tài liệu nguồn của dự án liên quan (lấy từ mục "Khám phá" của plan) và path spec đã duyệt `.devloopflow/specs/<id>.md` (nếu có) và path `.devloopflow/MEMORY.md` (nếu có; mục "Hay quên" liên quan thành case kiểm thêm). verify-ac đối chiếu chứng cứ với plan VÀ với các tài liệu đó (xem "Đối chiếu chứng cứ").
- TRƯỚC khi giao, agent chính chuẩn bị chỗ ghi: tạo thư mục `.devloopflow/verify/<id>/` và `.devloopflow/verify/<id>/evidence/` (chưa có thì tạo), xác định `<n>` (số `report-<n>.md` lớn nhất đang có + 1; chưa có thì 1), rồi truyền trong prompt, mục "Nơi ghi": path đích TUYỆT ĐỐI của `report-<n>.md` và `fails.md` (do agent chính ghi), thư mục `evidence/` (subagent ghi bằng chứng thô vào đó) và, nếu `fails.md` đã có, NỘI DUNG hiện tại của nó (để subagent trả về bản cập nhật đầy đủ).
- Subagent chỉ chạy kiểm tra, ghi bằng chứng thô vào `evidence/` và TRẢ VỀ report cùng `fails.md` dạng văn bản (khối `REPORT-FILE` và `FAILS-FILE`). Lý do: Claude Code chặn subagent ghi file báo cáo (Write trả lỗi "Subagents should return findings as text, not write report files"); đã tái hiện bằng subagent thật: `fails.md` và `evidence/` ghi được nhưng `report-<n>.md` bị chặn. Đây là quy tắc của nền tảng, không phải thiếu quyền, nên KHÔNG lách (không đổi tên file, không ghi bằng shell).
- **Agent chính ghi file từ output của subagent** (đây là đường chính, không phải dự phòng): chép NGUYÊN VĂN nội dung khối `REPORT-FILE` vào đúng path đích `report-<n>.md` và khối `FAILS-FILE` vào `fails.md`; không sửa kết luận, không thêm bớt, không tóm tắt, không viết lại, không tự đổi trạng thái AC. Rồi mở lại từng file đã ghi để xác nhận có đủ mục theo template (`templates/verify-report.md`, `templates/fails.md`) và khớp với phần tóm tắt của subagent; thiếu mục hoặc cụt giữa chừng thì gửi lại cho subagent (SendMessage hoặc giao mới) bổ sung, không tự điền. Ghi vào task: "report và fails do agent chính ghi từ output của ac-verifier". Agent chính vẫn KHÔNG tự kiểm AC thay subagent. Output thiếu khối `REPORT-FILE` hoặc `FAILS-FILE` thì yêu cầu subagent trả lại, không tự soạn.
- Kiểm AC báo "Lệch tài liệu" (plan khác tài liệu dự án) → dừng và báo user, không tự fix, không tự chọn bên nào.
- Có FAIL (không phải Lệch tài liệu) → agent chính DỪNG: không tự sửa, không tự chạy lại verify-ac; trình user từng FAIL, task `blocked`. User tự sửa (hoặc dùng `/devloopflow:fix-verify <id>`, tức nhờ agent chính giao MỘT lần `tdd` theo quy trình bước 8) rồi gọi verify-ac chạy lại riêng. Mọi AC phải PASS mới đóng được task. Không có vòng sửa, không review sau verify-ac. Mọi FAIL được lưu vào `.devloopflow/verify/<id>/fails.md` (sổ FAIL do `ac-verifier` tạo và cập nhật) để làm việc sau, kể cả khi đóng phiên.
- Kiểm AC lại (user gọi riêng sau khi sửa): truyền danh sách AC cần chạy lại (mặc định các mục trạng thái `mở` trong `.devloopflow/verify/<id>/fails.md`). Chạy lại CHỈ các AC đó, ghi `report-<n+1>.md`, bằng chứng `r<n+1>-...`, ghi rõ AC không chạy lại. Muốn bắt hồi quy thì yêu cầu chạy lại verify-ac toàn bộ AC. Task chỉ đóng khi kết quả mới nhất của MỌI AC là PASS.
- Đường dẫn tài liệu phải truyền (tuyệt đối): `references/ac-verifier.md`, `templates/verify-report.md`, `templates/fails.md` (cạnh file này).
- Vai trò và cách giao: `role.md`, `../conventions/references/nen-tang.md`.
- Dùng rời (không có plan/task file): AC do user hoặc tài liệu dự án cung cấp, xem "Chế độ dùng rời" trong `role.md`.
- Dẫn path report vào "Lịch sử kiểm AC" của task.
- Tick AC trong plan: sau mỗi lần chạy, agent chính (không phải subagent) mở plan active `.devloopflow/plans/active/<id>.md` và đổi `- [ ]` thành `- [x]` cho mọi AC có kết quả PASS trong report (cả `E2E-AC-n` và `ST-n.AC-k`, theo bằng chứng của report). AC FAIL hoặc không được chạy lần này giữ nguyên trạng thái cũ. Chạy lại có AC FAIL cũ chuyển PASS thì tick lúc đó. Không bao giờ bỏ tick của AC đã tick, trừ khi chạy lại toàn bộ cho thấy hồi quy: khi đó đổi lại `[ ]` và ghi lý do vào task. Dùng rời không có plan thì bỏ qua bước này.

## Đối chiếu chứng cứ (kiểm AC)
- Với MỖI AC, kiểm AC kết luận "Đúng / Sai" bằng cách so 3 thứ: (a) kết quả thật vừa thu được (output lệnh, response curl, screenshot, log test), (b) kết quả mong đợi trong plan, (c) tài liệu nguồn của dự án mà quy tắc đó xuất phát (spec của task `.devloopflow/specs/<id>.md`, PRD, API spec, quy tắc, schema, code hiện có). Ngoài từng AC còn đối chiếu cấp tính năng với spec: mục tiêu có AC Đúng, không làm thừa phi mục tiêu, không rơi vào phản mục tiêu, tuân thủ ràng buộc (mục "Đối chiếu spec" trong report).
- Mỗi AC trong báo cáo ghi: trích NGUYÊN VĂN từ tài liệu (kèm path:dòng); kết quả thật nguyên văn (hoặc path file bằng chứng); kết luận; nếu Sai ghi chỗ lệch cụ thể.
- Kiểm AC tự mở và đọc tài liệu nguồn, không chỉ dựa vào đoạn trích trong plan.
- Chỉ kết luận Đúng khi (a) khớp (b) và (b) khớp (c). Khớp plan nhưng lệch tài liệu → "Lệch tài liệu": ghi cả hai nguyên văn, đánh FAIL, không tự quyết bên nào đúng.
- Hành vi tài liệu không nói rõ: ghi "Tài liệu không quy định" và đưa vào đề xuất, không tự suy ra đúng/sai.
- Chứng cứ phải thật: chỉ ghi kết quả của lệnh/bước đã thực sự chạy; không có chứng cứ thì AC là FAIL. Chứng cứ đủ để người khác kiểm lại: lệnh/bước đã chạy, input, output, thời điểm, path file trong `.devloopflow/verify/<id>/evidence/`.
