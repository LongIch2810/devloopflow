# Giao subagent theo nền tảng

Plugin hỗ trợ **Claude Code**, **Codex** và **OpenCode**; dùng được với các dòng model **Claude**, **OpenAI** (Codex) và **DeepSeek**. DeepSeek không có CLI riêng: dùng như model provider qua Claude Code, Codex hoặc OpenCode (xem `deepseek.md`). Skill chỉ nói "giao cho subagent `<vai trò>`"; cách thực hiện nằm ở file riêng của từng nền tảng (chuyển thể theo cách superpowers tách `claude-code-tools.md` và `codex-tools.md`, obra/superpowers, MIT):
- Claude Code: `claude-code.md` (cạnh file này).
- Codex: `codex.md` (cạnh file này).
- OpenCode: `opencode.md` (cạnh file này).
- Dòng model DeepSeek (trên cả ba nền tảng): `deepseek.md` (cạnh file này).
Skill viết bằng từ vựng của Claude Code ("giao subagent", "Skill"); `codex.md` và `opencode.md` dịch sang công cụ của từng nền tảng. Đọc đúng file của nền tảng đang chạy, và tin danh sách công cụ THẬT của phiên hơn mọi bảng trong tài liệu khi chúng mâu thuẫn.

## Vai trò, file prompt, mức model mặc định
| Vai trò | Skill sở hữu | File prompt (dùng chung) | Mức model mặc định | Agent OpenCode gợi ý |
|---|---|---|---|---|
| explorer | explore | `explore/role.md` | nhỏ (tìm kiếm cơ học, chỉ đọc) | `dlf-explorer` |
| spec-reviewer | write-spec | `write-spec/role.md` | vừa, chỉ đọc | `dlf-spec-reviewer` |
| planner | write-plan | `write-plan/role.md` | mạnh (thiết kế) | `dlf-planner` |
| tdd | tdd-task | `tdd-task/role.md` | vừa | `dlf-tdd` |
| code-reviewer | review-code | `review-code/role.md` | vừa, chỉ đọc (xem "Chọn model") | `dlf-code-reviewer` |
| ac-verifier | verify-ac | `verify-ac/role.md` | vừa | `dlf-ac-verifier` |

## Chọn model (chuyển thể từ "Model Selection" của superpowers)
Dùng model yếu nhất đủ sức làm vai trò đó, để tiết kiệm chi phí và tăng tốc. Ba mức: **nhỏ**, **vừa**, **mạnh**, ánh xạ sang tên dòng model của từng dòng model (luôn dùng bản mới nhất của dòng đó; không chép cứng model ID có số phiên bản vào tài liệu — khi gọi, lấy model ID thật của đúng dòng trong danh sách model của phiên):

| Mức | Claude Code (Agent tool nhận bí danh) | Codex (dòng model) | DeepSeek | Dùng cho |
|---|---|---|---|---|
| mạnh | `opus` | `sol` | `flash` (effort `max`) | `planner`; `code-reviewer` khi diff lớn/rủi ro; vòng sửa 4-5 |
| vừa | `sonnet` | `terra` | `flash` (effort `high`) | `tdd`, `spec-reviewer`, `ac-verifier`; `code-reviewer` mặc định |
| nhỏ | `haiku` | `luna` | `flash` (effort `low`) | `explorer` (việc cơ học) |

Chi tiết cách ghi từng tên: `claude-code.md`, `codex.md`, `opencode.md` (OpenCode chọn model trong cấu hình agent, dạng `<provider>/<model>` hoặc `<provider>/<model>#<variant>`), `deepseek.md`. Với DeepSeek: dùng dòng `flash` (bản mới nhất) cho cả ba mức, phân biệt mức bằng effort `low`/`high`/`max`; dòng `pro` cũ hơn, yếu hơn ở coding/agent và đắt hơn nên không dùng mặc định.

Trên Codex dùng trực tiếp bảng vai trò và effort trong `codex.md` khi chọn model cho một bước. Bảng chung ở đây mô tả các tầng giữa nhiều nền tảng.

- **LUÔN ghi rõ model khi giao subagent** (trên Codex ghi cả `reasoning_effort`; trên OpenCode chọn đúng agent đã cấu hình model theo mức). Bỏ trống thì subagent kế thừa model của phiên, thường là model đắt nhất, làm mất tác dụng của việc chọn model theo vai trò, nên phải ghi rõ.
- **Việc cơ học** (tìm kiếm, khám phá, spec rõ ràng, 1-2 file): mức nhỏ hoặc vừa. `explorer` mặc định nhỏ.
- **Việc cần phối hợp nhiều file, gỡ lỗi, đánh giá**: mức vừa (`tdd`, `spec-reviewer`, `ac-verifier`).
- **Việc thiết kế và kiến trúc**: mức mạnh (`planner`).
- **Code review**: chọn theo kích thước, độ phức tạp và rủi ro của diff. Diff nhỏ, cơ học: vừa. Diff lớn hoặc rủi ro cao (bảo mật, đổi dữ liệu hoặc API, đồng thời): mạnh.
- **Vòng sửa 4-5** (xem `../SKILL.md` mục "Vòng sửa và leo thang model"): giao phiên sạch và tăng model hoặc effort theo quy tắc nền tảng. Trên Codex áp dụng giới hạn Astra trong `codex.md`.
- **Tính chi phí của cả task.** Mức nhỏ phù hợp khi đầu việc và cách kiểm đã rõ. Giữ mức **vừa làm mức sàn** cho reviewer và `tdd`. Khi model nhẹ làm tăng lượt sửa, so lại chi phí và kết quả nghiệm thu theo `chi-phi-token.md` (cạnh file này).
- Dòng `model:` và `effort:` trong frontmatter của `role.md` chỉ ghi mức tham khảo; không có gì tự áp dụng chúng (plugin không có thư mục `agents/` cho Claude Code/Codex; với OpenCode, vai trò vẫn nạp bằng `role.md` vào prompt còn agent `dlf-*` chỉ mang model/quyền), nên mỗi lần giao vẫn phải chọn đúng model/agent.

## Nền tảng không bật subagent
Áp dụng khi Codex không có `spawn_agent`, OpenCode không gọi được công cụ `subagent`, hoặc nền tảng không giao subagent được:
- Chạy từng vai trò tuần tự trong ngữ cảnh mới (phiên mới hoặc sau khi xóa ngữ cảnh), chỉ nạp `role.md` + đầu vào tương ứng; không mang lập luận của vai trò trước sang.
- Vai trò "context sạch" (spec-reviewer, code-reviewer, ac-verifier) mất tính độc lập nếu chạy chung ngữ cảnh với người viết: ghi rõ giới hạn này cho user trong report.
- Không đổi được model: ghi vào task "không leo thang được model: <lý do>" và báo user trong phiên.
