# devloopflow

Plugin quy trình phát triển phần mềm cho **Claude Code** và **Codex**. Dùng từng skill rời, hoặc chạy cả chuỗi bằng một lệnh. Nội dung tiếng Việt.

Flow đầy đủ: khám phá → làm rõ → **spec (user duyệt spec)** → plan → audit plan → **cổng duyệt (user phải nói rõ "duyệt")** → TDD theo sub-task → kiểm tra toàn bộ → code review (tối đa 5 vòng sửa) → kiểm AC có bằng chứng (chạy một lần; FAIL thì bạn sửa rồi gọi verify-ac chạy lại riêng; mọi AC phải PASS mới đóng) → đóng task. Mọi lỗi đã sửa được ghi vào `.devloopflow/errors/` và được đọc lại ở 7 thời điểm để không lặp.

## Skill

| Skill | Dùng rời để | Là bước nào của `run` |
|---|---|---|
| `init` | Khảo sát dự án thật, tạo `.devloopflow/devloopflow.md` (và `AGENTS.md`, `CLAUDE.md` nếu chưa có) | Chạy một lần trước bước 1 |
| `run` | Chạy toàn bộ flow | Điều phối |
| `explore` | Khảo sát tài liệu và code cho một task | 1 |
| `write-spec` | Viết spec thiết kế (làm cái gì, vì sao) vào `.devloopflow/specs/`, chờ bạn duyệt trước khi viết plan (chuyển thể từ brainstorming của superpowers) | 2b |
| `write-plan` | Làm rõ yêu cầu và viết plan chi tiết | 2, 3 |
| `audit-plan` | Audit một plan bằng subagent context sạch | 3b |
| `tdd-task` | Làm một sub-task, hoặc fix lỗi/finding, bằng TDD kỷ luật superpowers: không code production khi chưa có test đỏ (Red → Xác minh Red → Green → Xác minh Green → Refactor); có bug thì viết test tái hiện đỏ trước | 6 (và 8, 9 khi fix finding) |
| `review-code` | Review độc lập, tối đa 5 vòng sửa (vòng 4-5 leo thang model) | 8 |
| `verify-ac` | Nghiệm thu từng AC bằng chứng cứ thật | 9 |
| `fix-verify` | Sửa các FAIL còn mở của `verify-ac` (đọc `fails.md`, giao `tdd` một lần, ghi `errors/`); tùy chọn kiểm lại một lần | 9 (khi có FAIL) |
| `fix-backlog` | Xử lý các lỗi nhẹ (Low, Very Low) trong `.devloopflow/review/backlog.md`: giao `tdd` một lần, ghi `errors/`, cập nhật trạng thái | Chạy rời, sau khi đóng task |
| `record-error` | Ghi lỗi đã sửa vào `.devloopflow/errors/` | 8, 9, 10 |
| `conventions` | (nền tảng) quy tắc ghi chép, thư mục, .devloopflow/errors/, cách giao subagent | mọi bước |

Gọi trên Claude Code: `/devloopflow:run <mô tả task>`, `/devloopflow:write-plan ...`, `/devloopflow:review-code ...`. Tiếp tục task dở: `/devloopflow:run <id trong .devloopflow/tasks/active/>`.

## Subagent

`explorer`, `spec-reviewer`, `planner`, `plan-auditor`, `tdd`, `code-reviewer`, `ac-verifier`. Prompt của từng vai trò nằm ở `skills/<skill>/role.md` (nguồn duy nhất, dùng được trên mọi nền tảng). Claude Code dùng thêm bản sao trong `agents/` (có tools, model, effort). Sửa `role.md` xong chạy `scripts/sync-agents.sh`.

Plugin chỉ hỗ trợ Claude Code và Codex. Cách giao subagent và chọn model: `skills/conventions/references/nen-tang.md` (chung), `claude-code.md`, `codex.md`. Codex cần `multi_agent = true` trong `~/.codex/config.toml`.

## Cấu hình theo dự án

Sau khi cài, chạy `/devloopflow:init` trong dự án: skill khảo sát dự án thật (stack, cấu trúc, module, dữ liệu/API, lệnh, test, quy ước) rồi tạo `.devloopflow/devloopflow.md` (context + cấu hình), và tạo `AGENTS.md`, `CLAUDE.md` nếu dự án chưa có (file đã có thì không đụng). Mẫu: `skills/conventions/templates/devloopflow.md`. Plugin không lưu trạng thái; mọi thứ plugin sinh ra nằm trong thư mục `.devloopflow/` của từng dự án (`init` tạo sẵn đủ bộ khung, xem `skills/init/SKILL.md`): `specs/` (spec đã duyệt), `plans/` (draft, active, completed, audits), `devloopflow.md` (context dự án do `init` tạo), `approved/` (bản plan đã duyệt), `tasks/` (active, completed), `errors/`, `verify/` (`report-<n>.md` và `fails.md` được commit; thư mục `evidence/` bên trong bị `.gitignore` chặn). `review/` là thư mục riêng của `review-code`, hiện có `backlog.md` ghi các lỗi nhẹ (Low, Very Low) bạn chọn xử lý sau (được commit). `.devloopflow/.gitignore` (do `init` tạo) chặn `verify/*/evidence/` không cho đưa lên git. Ngoài thư mục đó plugin chỉ tạo `AGENTS.md`/`CLAUDE.md` nếu dự án chưa có.

## Cài đặt

Claude Code:
```
/plugin marketplace add LongIch2810/devloopflow
/plugin install devloopflow@devloopflow-dev
```
Thử từ thư mục local: `/plugin marketplace add /duong/dan/toi/devloopflow`.

Codex: manifest ở `.codex-plugin/plugin.json` và `.agents/plugins/marketplace.json` (cùng kiểu superpowers); thêm marketplace từ repo này trong Codex rồi cài `devloopflow`.

## Cấu trúc

```
devloopflow/
├── .claude-plugin/   .codex-plugin/   .agents/plugins/
├── agents/           # bản sao role.md cho Claude Code
├── scripts/sync-agents.sh
└── skills/<skill>/SKILL.md [+ role.md] [+ references/] [+ templates/]
```

## Quy tắc cốt lõi

Không bịa, không tóm tắt khi ghi file, mọi fact có nguồn; không viết code trước khi plan được duyệt; code do `tdd` viết (kể cả sửa lỗi: test tái hiện đỏ trước, rồi mới sửa), review và kiểm AC do subagent context sạch; finding High/Medium phải fix ngay qua test tái hiện, finding Low/Very Low ghi sổ hoãn để user quyết ở cuối; không đụng git; docs của dự án mâu thuẫn skill thì theo docs dự án.

## Ghi nguồn

Kỷ luật TDD (`skills/tdd-task/`) và quy tắc viết test (`references/writing-good-tests.md`) chuyển thể sang tiếng Việt từ skill `test-driven-development` của [obra/superpowers](https://github.com/obra/superpowers) (giấy phép MIT, Copyright (c) 2025 Jesse Vincent).
