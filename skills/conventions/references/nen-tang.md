# Giao subagent theo nền tảng

Plugin chỉ hỗ trợ **Claude Code** và **Codex**. Skill chỉ nói "giao cho subagent `<vai trò>`"; cách thực hiện nằm ở file riêng của từng nền tảng (chuyển thể theo cách superpowers tách `claude-code-tools.md` và `codex-tools.md`, obra/superpowers, MIT):
- Claude Code: `claude-code.md` (cạnh file này).
- Codex: `codex.md` (cạnh file này).
Skill viết bằng từ vựng của Claude Code ("giao subagent", "Skill"); `codex.md` dịch sang công cụ của Codex. Đọc đúng file của nền tảng đang chạy, và tin danh sách công cụ THẬT của phiên hơn mọi bảng trong tài liệu khi chúng mâu thuẫn.

## Vai trò, file prompt, mức model mặc định
| Vai trò | Skill sở hữu | File prompt (dùng chung) | Mức model mặc định |
|---|---|---|---|
| explorer | explore | `explore/role.md` | nhỏ (tìm kiếm cơ học, chỉ đọc) |
| spec-reviewer | write-spec | `write-spec/role.md` | vừa, chỉ đọc |
| planner | write-plan | `write-plan/role.md` | mạnh (thiết kế) |
| tdd | tdd-task | `tdd-task/role.md` | vừa |
| code-reviewer | review-code | `review-code/role.md` | vừa, chỉ đọc (xem "Chọn model") |
| ac-verifier | verify-ac | `verify-ac/role.md` | vừa |

## Chọn model (chuyển thể từ "Model Selection" của superpowers)
Dùng model yếu nhất đủ sức làm vai trò đó, để tiết kiệm chi phí và tăng tốc. Ba mức: **nhỏ**, **vừa**, **mạnh**, ánh xạ sang model của từng nền tảng (luôn dùng bản mới nhất của dòng đó):

| Mức | Claude Code (Agent tool nhận bí danh, bí danh trỏ bản mới nhất) | Codex |
|---|---|---|
| mạnh | `opus` (hiện là Opus 5.5) | `sol` (`gpt-6.1-sol`) |
| vừa | `sonnet` (hiện là Sonnet 5.5) | `terra` (`gpt-6.1-terra`) |
| nhỏ | `haiku` (hiện là Haiku 5.5) | `luna` (`gpt-6-luna`) |

Chi tiết cách ghi từng tên: `claude-code.md` và `codex.md`.

- **LUÔN ghi rõ model khi giao subagent** (trên Codex ghi cả `reasoning_effort`). Bỏ trống: trên Claude Code dùng `model` trong frontmatter của vai trò (mặc định dự phòng); trên Codex subagent kế thừa model của phiên, thường là model đắt nhất. Cả hai đều làm mất tác dụng của việc chọn model theo vai trò, nên vẫn phải ghi rõ.
- **Việc cơ học** (tìm kiếm, khám phá, spec rõ ràng, 1-2 file): mức nhỏ hoặc vừa. `explorer` mặc định nhỏ.
- **Việc cần phối hợp nhiều file, gỡ lỗi, đánh giá**: mức vừa (`tdd`, `spec-reviewer`, `ac-verifier`).
- **Việc thiết kế và kiến trúc**: mức mạnh (`planner`).
- **Code review**: chọn theo kích thước, độ phức tạp và rủi ro của diff. Diff nhỏ, cơ học: vừa. Diff lớn hoặc rủi ro cao (bảo mật, đổi dữ liệu hoặc API, đồng thời): mạnh.
- **Vòng sửa 4-5** (xem `../SKILL.md` mục "Vòng sửa và leo thang model"): model cao hơn ít nhất một bậc so với người sửa đang bị kẹt.
- **Số lượt tốn kém hơn giá token.** Model nhỏ nhất thường mất gấp 2-3 lần số lượt với việc nhiều bước nên tổng chi phí lại cao hơn. Lấy mức **vừa làm mức sàn** cho reviewer và cho `tdd` (plan của plugin mô tả bằng lời và AC, không có sẵn code đầy đủ để chép).
- File frontmatter `agents/*.md` (Claude Code) chỉ là mặc định dự phòng cho mức trên; quy tắc ghi rõ model khi giao vẫn bắt buộc.

## Nền tảng không bật subagent
Áp dụng khi Codex chưa bật `multi_agent` (hoặc nền tảng không giao subagent được):
- Chạy từng vai trò tuần tự trong ngữ cảnh mới (phiên mới hoặc sau khi xóa ngữ cảnh), chỉ nạp `role.md` + đầu vào tương ứng; không mang lập luận của vai trò trước sang.
- Vai trò "context sạch" (spec-reviewer, code-reviewer, ac-verifier) mất tính độc lập nếu chạy chung ngữ cảnh với người viết: ghi rõ giới hạn này cho user trong report.
- Không đổi được model: ghi vào task "không leo thang được model: <lý do>" và báo user trong phiên.
