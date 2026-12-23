---
name: explore
description: Khám phá tài liệu và code liên quan đến một task trước khi lên plan - giao subagent explorer (chỉ đọc, rẻ), agent chính đọc lại kiểm chứng từng path. Dùng rời khi chỉ cần khảo sát repo; cũng là bước 1 của /devloopflow:run. Explore a codebase and docs for a task.
argument-hint: "<mô tả task>"
---

# explore

Trên Codex, gọi `explorer` bằng `spawn_agent` với `fork_turns: "none"`, model dòng nhỏ (`luna`), `reasoning_effort: "high"`. Chọn model ID thật của đúng dòng đó trong danh sách model của phiên: `../conventions/references/codex.md`.

Trên Claude Code, gọi `explorer` bằng Agent tool với `subagent_type: "general-purpose"` và `model: "haiku"` (luôn truyền `model`, không để kế thừa model phiên).

Trên OpenCode, gọi `explorer` bằng công cụ `subagent` với `agent: "dlf-explorer"` (chưa cấu hình: `explore` hoặc `general`), `prompt` = nội dung `role.md` + đầu vào; model chọn trong cấu hình agent theo mức nhỏ (`../conventions/references/opencode.md`). Dùng DeepSeek: dùng dòng `flash` (bản mới nhất), effort theo mức (nhỏ `low`, vừa `high`, mạnh `max`) theo `../conventions/references/deepseek.md`.

Input: `$ARGUMENTS` (mô tả task nguyên văn của user).

Bước 0: đọc `../conventions/SKILL.md` và `.devloopflow/devloopflow.md` (nếu có).

## Dùng rời
Kết quả là danh sách đã kiểm chứng (tài liệu, vị trí code, quy tắc, CHƯA TÌM THẤY, lỗi cũ liên quan) trả cho user trong phiên. Không tạo task file, không viết plan.

## Trong flow `run`
Đây là bước 1; `run` tạo `.devloopflow/tasks/active/<id>.md` sau khi skill này xong.

## Các bước
1. Gọi subagent `explorer` (haiku, chỉ đọc). Truyền: mô tả task NGUYÊN VĂN của user, cấu trúc thư mục gốc của dự án và của các thư mục tài liệu và mã nguồn chính (agent chính tự dò bằng cách liệt kê thư mục, không giả định tên thư mục), path các file hướng dẫn dự án nếu có (`CLAUDE.md`, `AGENTS.md`, `README`...) và path tuyệt đối tới `.devloopflow/devloopflow.md` (nếu có: bản đồ tài liệu nguồn, lệnh, chỗ rủi ro). Không truyền lập luận của agent chính. Explorer trả: từ khóa đã tìm, tài liệu liên quan (path:dòng + trích nguyên văn), vị trí code liên quan (path:dòng + ký hiệu), quy tắc bắt buộc của dự án, mục "CHƯA TÌM THẤY".
   - Vai trò, prompt và cách giao: `role.md` (cạnh file này) và `../conventions/references/nen-tang.md`. Không cần đường dẫn tài liệu cho vai trò này.
2. Agent chính ĐỌC LẠI kết quả của explorer, không tin mù: mở từng path, xác nhận file tồn tại và đoạn trích khớp nguyên văn; path không có thật hoặc trích sai thì loại bỏ và ghi lại. Đọc đầy đủ các tài liệu chính (CLAUDE.md/AGENTS.md/`.devloopflow/devloopflow.md`/README, kiến trúc, quy tắc code, PRD/spec, plan cũ, code module liên quan, lệnh test/lint/chạy app). Tự dò thêm nếu từ khóa của explorer chưa phủ hết (ví dụ tài liệu quan hệ gián tiếp).
3. Mỗi fact ghi kèm path nguồn.
4. Mục "CHƯA TÌM THẤY" của explorer (đã kiểm lại) giữ nguyên để hỏi user (skill `write-plan` bước làm rõ, hoặc hỏi ngay nếu dùng rời).
5. Đọc `.devloopflow/errors/` theo mục ".devloopflow/errors/ được đọc ở 6 thời điểm" trong `../conventions/SKILL.md` (explorer không thay việc này); giữ danh sách lỗi liên quan (path + quy tắc phòng tránh nguyên văn) để truyền cho planner.
6. Đọc `.devloopflow/review/backlog.md` (đã chuyển sang thư mục thì `backlog/INDEX.md`) (nếu có): mục `chờ xử lý` cùng file hoặc module với task thì liệt kê trong kết quả khám phá (id, file:dòng, tóm tắt) để user quyết có gộp vào task không.
7. Đọc `.devloopflow/MEMORY.md` (nếu có): mục liên quan module hoặc loại việc của task ("Đã học được", "Hay quên", "Ý của user") liệt kê trong kết quả khám phá (id `M-<n>`, một dòng) để truyền cho planner và để hỏi user khi mâu thuẫn.
