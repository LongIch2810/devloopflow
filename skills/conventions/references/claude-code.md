# Claude Code: giao subagent

Claude Code là nền tảng tham chiếu: skill dùng từ vựng của nó. Quy tắc chung và bảng vai trò: `nen-tang.md`.

## Giao việc
- Dùng Agent tool với `subagent_type` là `devloopflow:<vai trò>` (ví dụ `devloopflow:planner`, `devloopflow:ac-verifier`). Các file `agents/*.md` của plugin là bản sao của `role.md` kèm frontmatter (`tools`, `model`, `effort`), tạo bằng `scripts/sync-agents.sh`.
- Prompt giao việc gồm: đầu vào mà skill yêu cầu + mục "Đường dẫn tài liệu" với đường dẫn tuyệt đối.
- Quyền công cụ của vai trò nằm ở frontmatter: `spec-reviewer` và `code-reviewer` không có Write/Edit; `planner` chỉ Write plan nháp; `ac-verifier` chỉ Write trong `.devloopflow/verify/<id>/`. Frontmatter chỉ giới hạn được công cụ, không giới hạn được đường dẫn: các giới hạn "chỉ ghi file X" và "không sửa code" của `planner`, `code-reviewer` (có Bash) và `ac-verifier` là quy ước trong prompt; agent chính kiểm `git status`/`git diff --stat` sau khi vai trò trả về (chỉ đọc, không đụng git).

## Chọn model và effort
- **Luôn truyền tham số `model` của Agent tool khi giao việc.** Không truyền thì dùng `model` trong frontmatter của vai trò; frontmatter chỉ là mặc định dự phòng.
- Mức model → bí danh Claude: nhỏ = `haiku`, vừa = `sonnet`, mạnh = `opus`. Agent tool nhận bí danh (không nhận ID đầy đủ), và bí danh trỏ tới bản mới nhất của dòng đó (hiện là Haiku 5.5, Sonnet 5.5, Opus 5.5), nên không cần sửa tài liệu mỗi lần ra bản mới. Mặc định hiện tại của frontmatter: `explorer` haiku, `planner` opus, các vai trò còn lại sonnet, `effort: high`.
- Agent tool còn có bí danh `fable` (Fable 5.1). Plugin không dùng trừ khi user chỉ định.
- Review diff lớn hoặc rủi ro cao: truyền `model: opus` cho `code-reviewer` dù frontmatter là sonnet (xem "Chọn model" trong `nen-tang.md`).
- **Vòng sửa 4-5 (leo thang):** giao `devloopflow:tdd` MỚI với tham số `model` cao hơn một bậc (sonnet lên `opus`).
- **Vòng sửa 1-3:** gửi tiếp cho chính subagent đang sửa bằng `SendMessage` (kèm finding còn mở nguyên văn) để nó giữ ngữ cảnh; không có thì giao `tdd` mới kèm path task file.

## Hỏi user
Chỉ agent chính hỏi được user (subagent không hỏi được). Câu hỏi cho user dồn lại một lượt, như skill quy định.
