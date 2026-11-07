---
name: conventions
description: Nền tảng dùng chung của plugin devloopflow - quy tắc ghi chép (không tóm tắt, không bịa), thư mục làm việc, cách đọc .devloopflow/errors/, file cấu hình .devloopflow/devloopflow.md, cách giao subagent trên Claude Code và Codex. Các skill devloopflow khác dẫn tới skill này. Shared conventions for devloopflow.
---

# conventions

Skill nền tảng: các skill `explore`, `write-spec`, `write-plan`, `audit-plan`, `tdd-task`, `review-code`, `verify-ac`, `fix-verify`, `fix-backlog`, `record-error`, `run` đều bắt đầu bằng việc đọc file này. Skill này không tự chạy việc gì. Số bước (1, 2, 2b, 3, 3b, 6, 7, 8, 9, 10) nhắc trong các skill là số bước của flow trong `../run/SKILL.md`.

## Cấu hình và context dự án: `.devloopflow/devloopflow.md`
- Nằm trong `.devloopflow/`; do `/devloopflow:init` tạo bằng cách khảo sát dự án thật. Có thì đọc đầu tiên và truyền path tuyệt đối cho subagent; mẫu: `templates/devloopflow.md` (cạnh file này).
- Chứa: tổng quan dự án, stack, cấu trúc và module, lệnh test/lint/typecheck/build/coverage/chạy app, dữ liệu/API, quy ước, cách kiểm AC, thư mục làm việc khác mặc định, danh sách tài liệu nguồn.
- Không có file: gợi ý user chạy `/devloopflow:init`; trong lúc chưa có thì dùng mặc định bên dưới và lệnh tìm được trong CLAUDE.md/AGENTS.md/README/package.json/Makefile (ghi path nguồn, không đoán).
- Mâu thuẫn: code thực tế > `.devloopflow/devloopflow.md`; CLAUDE.md/AGENTS.md > `.devloopflow/devloopflow.md`; docs của dự án mâu thuẫn skill này thì theo docs dự án. File lệch code thì báo user chạy lại `/devloopflow:init`.

## Thư mục làm việc mặc định (tự tạo nếu thiếu; `.devloopflow/devloopflow.md` có thể đổi đường dẫn)
Mọi thư mục và file do plugin sinh ra nằm trong `.devloopflow/` ở gốc dự án; `/devloopflow:init` tạo sẵn đủ bộ khung (xem `../init/SKILL.md` mục "Bộ khung"), skill khác vẫn tự tạo thư mục nào còn thiếu. Plugin KHÔNG tạo `plans/`, `tasks/`, `errors/`, `verify/`, `review/` hay `docs/plans/` ở gốc, và không ghi gì vào `docs/` của dự án. Ngoài `.devloopflow/` chỉ có: `AGENTS.md`, `CLAUDE.md` (do `init`, chỉ khi dự án chưa có), và code/test của dự án (chỉ subagent `tdd` được sửa).
- `.devloopflow/specs/<id>.md`: spec thiết kế (làm cái gì, vì sao) do `write-spec` viết, mẫu `write-spec/templates/spec.md`; được commit; sau khi user duyệt chỉ đổi khi user duyệt lại (ghi changelog).
- `.devloopflow/plans/draft/`, `.devloopflow/plans/active/`, `.devloopflow/plans/completed/`: plan nháp / đã duyệt đang làm / đã xong.
- `.devloopflow/plans/audits/<id>.audit-<n>.md`: report audit plan, `<n>` = lần audit thứ n của task (agent chính lưu, không di chuyển, không ghi đè lần trước).
- `.devloopflow/approved/<id>.md`: bản plan ĐÃ DUYỆT, không sửa. Review và kiểm AC đối chiếu vào đây. Chỉ đổi khi user duyệt thay đổi plan (ghi changelog).
- `.devloopflow/tasks/active/`, `.devloopflow/tasks/completed/`: mỗi task lớn 1 file `<id>.md`, tạo ngay sau bước 1 (`status: planning`).
- `.devloopflow/verify/<id>/`: `report-<n>.md` và `fails.md` (tóm tắt, được commit; `fails.md` là sổ FAIL còn mở / đã PASS để làm việc sau) và thư mục `evidence/` (bằng chứng thô: log, screenshot, script; bị `.devloopflow/.gitignore` chặn, không lên git).
- `.devloopflow/review/`: thư mục riêng của review-code (như `verify/` của verify-ac), lưu lâu dài các thứ reviewer để lại. Hiện có `backlog.md`: sổ lỗi nhẹ (Low, Very Low) user đã chọn xử lý sau, mẫu `templates/backlog.md`; được commit; chỉ thêm, không xoá. `init` tạo sẵn (chưa có mục nào).
- `.devloopflow/.gitignore`: chặn `verify/*/evidence/` (bằng chứng thô, nặng hoặc nhạy cảm) không cho đưa lên git, còn report và `fails.md` vẫn được commit (mẫu `templates/devloopflow-gitignore`). `init` tạo sẵn; skill nào gặp thiếu thì tạo, đã có thì giữ, chỉ thêm dòng `verify/*/evidence/` nếu thiếu. File `.gitignore` này được commit.
- `.devloopflow/errors/`: mỗi lỗi 1 file + `.devloopflow/errors/INDEX.md` (1 dòng/lỗi: `[tag] tóm tắt → file`).
- Template nằm trong từng skill: `run/templates/task.md`, `write-spec/templates/spec.md`, `write-plan/templates/plan.md`, `audit-plan/templates/plan-audit-report.md`, `verify-ac/templates/verify-report.md`, `record-error/templates/error.md`.

## Quy tắc ghi chép (áp dụng cho plan, task, error, verify-report và mọi file skill ghi ra)
- Ghi ĐẦY ĐỦ: không tóm tắt, không rút gọn, không cắt bớt, không bỏ mục nào của template. Mục không áp dụng: giữ tiêu đề, ghi "Không có" kèm lý do ngắn.
- Không bịa: chỉ ghi thông tin từ (a) tài liệu/code của dự án có dẫn path (kèm số dòng nếu có), (b) câu trả lời của user, (c) kết quả lệnh đã chạy thật. Không suy đoán, không điền cho đủ, không dùng kiến thức chung thay cho thông tin của dự án.
- Thông tin chưa có nguồn: ghi đúng "CHƯA CÓ NGUỒN" tại chỗ đó và đưa vào câu hỏi cho user (bước 2). Plan không được trình duyệt khi còn "CHƯA CÓ NGUỒN".
- Quy tắc nghiệp vụ, message lỗi, tên field, lệnh, output: trích nguyên văn, đúng từng ký tự, dẫn nguồn; không diễn đạt lại.
- Kết quả test/lệnh/curl/coverage: chép nguyên output thật (hoặc lưu file đầy đủ trong `.devloopflow/verify/<id>/evidence/` và dẫn path). Không viết lại bằng lời, không ghi "tất cả đều pass" mà không kèm output.
- Lịch sử (review, kiểm AC, changelog plan, occurrences của lỗi) chỉ thêm, không xoá hay viết lại mục cũ.
- Cập nhật file có sẵn: giữ nguyên phần không liên quan, chỉ sửa đúng phần cần đổi.
- "Tóm tắt" chỉ dùng trong tin nhắn báo user trong phiên, KHÔNG dùng trong nội dung file.

## Vòng sửa và leo thang model (review bước 8)
- Mỗi vòng lặp "báo lỗi → sửa → kiểm lại" có tối đa **5 vòng sửa**. Lần review đầu là vòng 1; mỗi vòng sửa = một lần giao `tdd` sửa MỌI finding High/Medium đang mở + một lần kiểm lại (review lại, đánh số vòng tiếp theo). Hết vòng sửa thứ 5 mà còn finding High/Medium: agent chính KHÔNG tự sửa, liệt kê toàn bộ cho user (kèm bằng chứng) và chờ quyết.
- Kiểm AC (bước 9) KHÔNG có vòng sửa: chạy một lần; FAIL thì dừng, user tự sửa rồi gọi verify-ac chạy lại riêng (xem `../run/SKILL.md` bước 9). Quy tắc dưới đây chỉ áp dụng cho review ở bước 8.
- **Vòng sửa 1-3**: giao `tdd`. Nền tảng gửi tiếp được cho chính subagent đó (Claude Code: `SendMessage`; Codex: `followup_task`) thì gửi finding còn mở nguyên văn để nó giữ ngữ cảnh; không thì giao `tdd` mới, kèm finding còn mở và path task file (có lịch sử các vòng sửa trước).
- **Dừng ở vòng sửa 3 (cổng thiết kế, theo superpowers)**: sửa không xong sau 3 vòng thường không phải thiếu một cách sửa nữa mà là thiết kế sai. Sau vòng sửa 3, nếu lần kiểm lại vẫn còn finding High/Medium chưa sửa đúng: agent chính DỪNG, KHÔNG sang vòng sửa 4. Trình user: finding còn mở, các vòng sửa đã thử (từ task file), mục "Dấu hiệu thiết kế sai" trong report của `tdd` làm bằng chứng (mỗi bản sửa lộ vấn đề mới ở chỗ khác, cần refactor lớn hơn phạm vi finding, sinh finding mới ở file/lớp khác), và câu hỏi "mẫu thiết kế/plan này còn đúng không, hay đang vá triệu chứng?". User quyết: (1) tiếp tục: sang vòng sửa 4-5 (leo thang model); hoặc (2) đổi hướng: dừng vòng sửa, sửa plan/thiết kế (qua `planner`, audit, duyệt như bước 4 của `run`), ghi quyết định vào task. Cấm sửa "thêm một lần nữa" khi chưa hỏi user.
- **Vòng sửa 4-5 (leo thang, chỉ sau khi user chọn tiếp tục ở cổng thiết kế)**: giao `tdd` MỚI trên model mạnh hơn ít nhất một bậc so với model mặc định của `tdd` (cách chọn và đổi model: `references/nen-tang.md` mục "Chọn model", `references/claude-code.md`, `references/codex.md`). Prompt nói rõ: "đã có <N> vòng sửa trước mà finding còn mở; bạn nhận việc này, đọc lịch sử các vòng sửa trong task file để biết đã thử gì rồi làm khác". Lý do: vòng lặp sống qua 3 vòng sửa thường nghĩa là người sửa không nhìn thấy vấn đề của chính mình; cần ngữ cảnh mới và năng lực cao hơn cùng lúc.
- **Mỗi vòng sửa**: agent chính ghi NGUYÊN VĂN report sửa của `tdd` kèm model đã dùng vào "Lịch sử review" của task (đây là bộ nhớ cho `tdd` mới ở vòng sau). Kiểm report có test tái hiện, lệnh đã chạy và output; rồi chạy bước 7, ghi `.devloopflow/errors/`, qua chốt chặn, rồi mới gọi kiểm lại.
- Finding mà lần kiểm lại báo "chưa sửa đúng" đi tiếp vòng sửa kế tiếp, KHÔNG tính là "lỗi lặp lần 2". "Lặp lần 2" chỉ là lỗi đã được xác nhận sửa đúng và đã ghi `.devloopflow/errors/`, rồi xuất hiện lại cùng nguyên nhân gốc: dừng và báo user.
- Agent chính không tự sửa finding trong phiên điều phối (giữ ngữ cảnh sạch, tránh sửa không qua review).

## .devloopflow/errors/ được đọc ở 7 thời điểm
1. Khám phá (bước 1).
2. Khi planner viết plan (bước 3).
3. Khi plan-auditor audit plan (bước 3b).
4. Trước mỗi sub-task (bước 6, subagent `tdd`).
5. Khi fix lỗi do review/kiểm AC tìm ra (bước 8, 9, subagent `tdd`); khi sửa finding audit plan thì đọc để tránh lặp (bước 3b).
6. Trong code review (subagent code-reviewer).
7. Trong kiểm AC (subagent ac-verifier).

Cách đọc: đọc `.devloopflow/errors/INDEX.md` → chọn mọi lỗi trùng tag module, lớp (controller/service/repo/UI...) hoặc loại việc (auth, validation, db, test...) → mở và đọc ĐẦY ĐỦ file chi tiết (nguyên nhân gốc, cách fix, quy tắc phòng tránh), không chỉ dòng INDEX. Không chắc liên quan thì vẫn mở đọc.

## Không tuyên bố khi chưa kiểm chứng (mọi agent, chuyển thể từ `verification-before-completion` của superpowers, MIT)
```
KHÔNG NÓI "XONG / PASS / ĐÃ SỬA / BUILD OK" NẾU CHƯA CHẠY LỆNH KIỂM NGAY TRONG LƯỢT ĐÓ
```
- Trước khi nói bất kỳ trạng thái nào (pass, xong, đã sửa, build ok, đủ yêu cầu), làm đủ 5 bước: (1) xác định lệnh nào chứng minh điều sắp nói; (2) chạy đủ lệnh đó, chạy mới; (3) đọc TOÀN BỘ output, xem exit code, đếm số lỗi; (4) output có khớp lời sắp nói không (không khớp thì nói trạng thái thật kèm output); (5) chỉ khi đó mới nói, kèm output hoặc path bằng chứng. Bỏ bước nào là nói dối, không phải kiểm chứng.
- Cái gì mới đủ chứng minh:
  | Muốn nói | Cần | Không đủ |
  |---|---|---|
  | Test pass | Output lệnh test: 0 failure | Lần chạy cũ, "chắc pass" |
  | Lint sạch | Output lệnh lint: 0 lỗi | Kiểm một phần, suy ra |
  | Build ok | Lệnh build: exit 0 | Lint pass, log trông ổn |
  | Lỗi đã sửa | Chạy lại đúng test/cách tái hiện ban đầu: pass | Code đã đổi nên chắc đã sửa |
  | Đủ yêu cầu | Đối chiếu từng AC với plan | Test xanh |
  | Subagent đã xong | Mở file đã đổi và tự chạy lại | Lời báo "thành công" |
- Cấm: "chắc là", "should", "probably", "có vẻ"; tỏ ra hài lòng ("Xong rồi!", "Hoàn hảo!") trước khi kiểm; tin report của subagent; kiểm một phần rồi suy ra; "chỉ lần này". Luật áp dụng cả cho cách nói khác nghĩa tương đương.
- Áp dụng cho: nội dung file ghi ra, report của subagent, tin báo cho user, và trước khi chuyển bước, đóng task hoặc giao việc cho subagent khác.
- Không chạy được lệnh kiểm: nói rõ "chưa kiểm được: <lý do>", không nói pass.

## Nguyên tắc bất biến chung
- Không đoán; không có tài liệu kiểm chứng thì hỏi.
- Không sửa, xoá hay skip test để cho pass.
- Không đụng tới git (không tạo nhánh, commit, push); chỉ được đọc `git status`/`git diff --stat`.
- Chỉ subagent `tdd` được sửa code và test của dự án; planner chỉ ghi `.devloopflow/plans/draft/<id>.md`; plan-auditor và code-reviewer chỉ đọc; ac-verifier chỉ ghi trong `.devloopflow/verify/<id>/`.

## Giao subagent theo nền tảng
Plugin chỉ hỗ trợ Claude Code và Codex. Xem `references/nen-tang.md` (chung), `references/claude-code.md`, `references/codex.md`. Mọi lần giao subagent đều phải truyền ĐƯỜNG DẪN TUYỆT ĐỐI của các file tài liệu mà vai trò đó cần (mục "Đường dẫn tài liệu" trong prompt), vì subagent không tự biết skill nằm ở đâu. Đường dẫn tuyệt đối tính từ thư mục chứa `SKILL.md` của skill đang chạy. Luôn ghi rõ model khi giao (trên Codex ghi cả `reasoning_effort`): bỏ trống thì subagent kế thừa model đắt nhất của phiên; cách chọn ở `references/nen-tang.md` mục "Chọn model".
