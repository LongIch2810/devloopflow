# Claude Code: giao subagent

Claude Code là nền tảng tham chiếu: skill dùng từ vựng của nó. Quy tắc chung và bảng vai trò: `nen-tang.md`.

## Giao việc
- Dùng Agent tool với `subagent_type: "general-purpose"` cho mọi vai trò. Plugin không có thư mục `agents/`: vai trò được nạp bằng prompt, giống Codex (`codex.md`), OpenCode (`opencode.md`) và cách superpowers làm.
- Tên vai trò (`tdd`, `planner`, `code-reviewer`, `ac-verifier`, `spec-reviewer`, `explorer`) KHÔNG phải agent đã đăng ký. KHÔNG đặt `subagent_type` là `tdd`, `devloopflow:tdd` hay tên vai trò nào (sẽ lỗi "Agent type ... not found"). Luôn `subagent_type: "general-purpose"` và nạp vai trò bằng prompt.
- Prompt giao việc gồm: nội dung file `role.md` của vai trò (đọc từ đường dẫn tuyệt đối; bỏ phần frontmatter giữa hai dòng `---` ở đầu file) + đầu vào mà skill yêu cầu + mục "Đường dẫn tài liệu" với đường dẫn tuyệt đối.
- Quyền công cụ KHÔNG được ép theo vai trò: subagent `general-purpose` có đủ công cụ. Các giới hạn "chỉ đọc", "chỉ ghi file X", "không sửa code" của `spec-reviewer`, `code-reviewer`, `planner`, `ac-verifier` là quy ước trong prompt (đã nằm sẵn trong `role.md`). Agent chính kiểm `git status`/`git diff --stat` sau khi vai trò trả về (chỉ đọc, không đụng git); thấy file ngoài phạm vi được phép bị đổi thì báo user ngay, không bỏ qua.

## Chọn model và effort
- **Luôn truyền tham số `model` của Agent tool khi giao việc.** Không truyền thì subagent kế thừa model của phiên (thường là model đắt nhất).
- Mức model → bí danh Claude: nhỏ = `haiku`, vừa = `sonnet`, mạnh = `opus`. Agent tool nhận bí danh (không nhận ID đầy đủ), và bí danh trỏ tới bản mới nhất của dòng đó, nên không cần sửa tài liệu mỗi lần ra bản mới. Mức mặc định theo vai trò: bảng trong `nen-tang.md` (`explorer` nhỏ, `planner` mạnh, các vai trò còn lại vừa). Dòng `model:` và `effort:` trong frontmatter của `role.md` chỉ ghi mức tham khảo, không có gì tự áp dụng chúng.
- Agent tool còn có bí danh `fable`. Plugin không dùng trừ khi user chỉ định.
- `effort` của Agent tool: chỉ `planner` truyền `effort: "high"`; các vai trò khác không đặt, để subagent dùng effort mặc định (trừ khi user yêu cầu rõ).
- Review diff lớn hoặc rủi ro cao: truyền `model: opus` cho `code-reviewer` thay vì `sonnet` mặc định (xem "Chọn model" trong `nen-tang.md`).
- **Vòng sửa 4-5 (leo thang):** giao một subagent `tdd` MỚI (nạp `role.md` của `tdd`) với tham số `model` cao hơn một bậc (`sonnet` lên `opus`).
- **Vòng sửa 1-3:** gửi tiếp cho chính subagent đang sửa bằng `SendMessage` (kèm finding còn mở nguyên văn) để nó giữ ngữ cảnh; không có thì giao `tdd` mới kèm path task file.
- **Dùng DeepSeek qua Claude Code:** giữ nguyên bí danh `haiku`/`sonnet`/`opus` trong mọi lời gọi; Claude Code ánh xạ chúng sang model DeepSeek theo các biến môi trường `ANTHROPIC_DEFAULT_HAIKU_MODEL`, `ANTHROPIC_DEFAULT_SONNET_MODEL`, `ANTHROPIC_DEFAULT_OPUS_MODEL` (chi tiết: `deepseek.md`). Không cần sửa skill.

## Hỏi user
Chỉ agent chính hỏi được user (subagent không hỏi được). Câu hỏi cho user dồn lại một lượt, như skill quy định.
