---
name: conventions
description: Nền tảng dùng chung của plugin devloopflow - quy tắc ghi chép (không tóm tắt, không bịa), thư mục làm việc, cách đọc .devloopflow/errors/, file cấu hình .devloopflow/devloopflow.md, cách giao subagent trên Claude Code, Codex và OpenCode, dùng DeepSeek như model provider. Các skill devloopflow khác dẫn tới skill này. Shared conventions for devloopflow.
---

# conventions

Skill nền tảng: các skill `init`, `doctor`, `run`, `small-task`, `status`, `resume`, `open-issues`, `explore`, `write-spec`, `write-plan`, `tdd-task`, `review-code`, `verify-ac`, `fix-verify`, `fix-backlog`, `record-error`, `sync-docs`, `reflect`, `remember` đều đọc hoặc dẫn tới file này (riêng `status`, `open-issues` chỉ đọc để in/đếm đúng quy tắc; `conventions` không tự chạy việc gì). Số bước (1, 2, 2b, 3, 6, 7, 8, 9, 10) nhắc trong các skill là số bước của flow trong `../run/SKILL.md`; task `mode: nhỏ` dùng số bước của `../small-task/SKILL.md`.

## Cấu hình quy trình cho dự án: `.devloopflow/devloopflow.md`
- Nằm trong `.devloopflow/`; do `/devloopflow:init` tạo bằng cách khảo sát dự án thật. Có thì đọc đầu tiên và truyền path tuyệt đối cho subagent; mẫu: `templates/devloopflow.md` (cạnh file này).
- Chứa cấu hình RIÊNG cho quy trình: lệnh đầy đủ (test toàn bộ, coverage, build, chạy app), cách kiểm AC thật (kèm lệnh tuyệt đối không chạy), cách viết test của dự án, chỗ rủi ro và quy tắc review riêng, bản đồ tài liệu nguồn (tài liệu nào chuẩn cho quy tắc nào, thứ tự ưu tiên khi mâu thuẫn), thư mục làm việc khác mặc định. KHÔNG chép lại giới thiệu chung (dự án làm gì, stack, cấu trúc, module): phần đó ở `AGENTS.md`/`CLAUDE.md`, `devloopflow.md` chỉ trỏ tới.
- Không có file: gợi ý user chạy `/devloopflow:init`; trong lúc chưa có thì dùng mặc định bên dưới và lệnh tìm được trong CLAUDE.md/AGENTS.md/README/package.json/Makefile (ghi path nguồn, không đoán).
- Mâu thuẫn: code thực tế > `.devloopflow/devloopflow.md`; CLAUDE.md/AGENTS.md > `.devloopflow/devloopflow.md`; docs của dự án mâu thuẫn skill này thì theo docs dự án. File lệch code thì báo user chạy lại `/devloopflow:init`.

## Thư mục làm việc mặc định (tự tạo nếu thiếu; `.devloopflow/devloopflow.md` có thể đổi đường dẫn)
Mọi thư mục và file do plugin sinh ra nằm trong `.devloopflow/` ở gốc dự án; `/devloopflow:init` tạo sẵn đủ bộ khung (xem `../init/SKILL.md` mục "Bộ khung"), skill khác vẫn tự tạo thư mục nào còn thiếu. Plugin KHÔNG tạo `plans/`, `tasks/`, `errors/`, `verify/`, `review/` hay `docs/plans/` ở gốc, và không tự ý ghi vào `docs/` của dự án (ngoại lệ duy nhất: skill `sync-docs` sửa tài liệu liên quan sau khi task xong, chỉ từng chỗ user đã duyệt). Ngoài `.devloopflow/` chỉ có: `AGENTS.md`, `CLAUDE.md` (do `init`, chỉ khi dự án chưa có), tài liệu do `sync-docs` sửa theo duyệt của user, và code/test của dự án (chỉ subagent `tdd` được sửa).
- `.devloopflow/specs/<id>.md`: spec thiết kế (làm cái gì, vì sao) do `write-spec` viết, mẫu `write-spec/templates/spec.md`; được commit; sau khi user duyệt chỉ đổi khi user duyệt lại (ghi changelog).
- `.devloopflow/plans/draft/`, `.devloopflow/plans/active/`, `.devloopflow/plans/completed/`: plan nháp / đã duyệt đang làm / đã xong.
- `.devloopflow/approved/<id>.md`: bản plan ĐÃ DUYỆT, không sửa. Review và kiểm AC đối chiếu vào đây. Chỉ đổi khi user duyệt thay đổi plan (ghi changelog); ngoại lệ duy nhất: khi đóng task (bước 10) chỉ thêm `status: completed` + link evidence.
- `.devloopflow/tasks/active/`, `.devloopflow/tasks/completed/`: mỗi task lớn 1 file `<id>.md`, tạo ngay sau bước 1 (`status: planning`).
- `.devloopflow/verify/<id>/`: `report-<n>.md` và `fails.md` (tóm tắt, được commit; `fails.md` là sổ FAIL còn mở / đã PASS / huỷ do đổi plan/spec để làm việc sau) và thư mục `evidence/` (bằng chứng thô: log, screenshot, script; bị `.devloopflow/.gitignore` chặn, không lên git).
- `.devloopflow/review/`: thư mục riêng của review-code (như `verify/` của verify-ac), lưu lâu dài các thứ reviewer để lại. Hiện có sổ lỗi nhẹ (Low, Very Low) do reviewer báo: agent chính ghi thẳng ở bước 8, xử lý sau bằng `fix-backlog`; được commit; chỉ thêm, không xoá; `init` tạo sẵn `backlog.md` (chưa có mục nào). Khi sổ phình thì tự tách thành thư mục `backlog/` (xem "Backlog lỗi nhẹ" bên dưới).
- `.devloopflow/.gitignore`: chặn `verify/*/evidence/` (bằng chứng thô, nặng hoặc nhạy cảm) không cho đưa lên git, còn report và `fails.md` vẫn được commit (mẫu `templates/devloopflow-gitignore`). `init` tạo sẵn; skill nào gặp thiếu thì tạo, đã có thì giữ, chỉ thêm dòng `verify/*/evidence/` nếu thiếu. File `.gitignore` này được commit.
- `.devloopflow/errors/`: mỗi lỗi 1 file + `.devloopflow/errors/INDEX.md` (1 dòng/lỗi: `[tag] tóm tắt → file`).
- `.devloopflow/MEMORY.md` (bản đồ) và `.devloopflow/memory/` (mỗi bài học một file `M-<n>.md`, `LOG.md`, `archive/`): bộ nhớ kinh nghiệm của dự án do `reflect` và `remember` ghi, mẫu `templates/MEMORY.md`, `memory-item.md`, `memory-log.md`; được commit; `init` tạo sẵn (xem mục "MEMORY.md" bên dưới).
- Template nằm trong từng skill: `../run/templates/task.md`, `../write-spec/templates/spec.md`, `../write-plan/templates/plan.md`, `../conventions/templates/devloopflow.md`, `../conventions/templates/devloopflow-gitignore`, `../conventions/templates/MEMORY.md`, `../conventions/templates/memory-item.md`, `../conventions/templates/memory-log.md`, `../conventions/templates/backlog.md`, `../conventions/templates/backlog-index.md`, `../conventions/templates/backlog-item.md`, `../verify-ac/templates/verify-report.md`, `../verify-ac/templates/fails.md`, `../record-error/templates/error.md`, `../record-error/templates/INDEX.md`, `../init/templates/agents-md.md`.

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
- Mỗi vòng lặp "báo lỗi → sửa → kiểm lại" có tối đa **5 vòng sửa**. Lần review đầu là vòng 1; mỗi vòng sửa = một lần giao `tdd` sửa MỌI finding Critical/High/Medium đang mở + một lần kiểm lại (review lại, đánh số vòng tiếp theo). Hết vòng sửa thứ 5 mà còn finding Critical/High/Medium: agent chính KHÔNG tự sửa, liệt kê toàn bộ cho user (kèm bằng chứng) và chờ quyết.
- Kiểm AC (bước 9) KHÔNG có vòng sửa: chạy một lần; FAIL thì dừng, user tự sửa rồi gọi verify-ac chạy lại riêng (xem `../run/SKILL.md` bước 9). Quy tắc dưới đây chỉ áp dụng cho review ở bước 8.
- **Vòng sửa 1-3**: giao `tdd`. Nền tảng gửi tiếp được cho chính subagent đó (Claude Code: `SendMessage`; Codex: `followup_task`; OpenCode: gọi lại `subagent` kèm `sessionID` được trả về) thì gửi finding còn mở nguyên văn để nó giữ ngữ cảnh; không thì giao `tdd` mới, kèm finding còn mở và path task file (có lịch sử các vòng sửa trước).
- **Dừng ở vòng sửa 3 (cổng thiết kế, theo superpowers)**: sửa không xong sau 3 vòng thường không phải thiếu một cách sửa nữa mà là thiết kế sai. Sau vòng sửa 3, nếu lần kiểm lại vẫn còn finding Critical/High/Medium (cũ chưa sửa đúng, hoặc mới phát sinh ở lần quét lại): agent chính DỪNG, KHÔNG sang vòng sửa 4. Trình user: finding còn mở, các vòng sửa đã thử (từ task file), mục "Dấu hiệu thiết kế sai" trong report của `tdd` làm bằng chứng (mỗi bản sửa lộ vấn đề mới ở chỗ khác, cần refactor lớn hơn phạm vi finding, sinh finding mới ở file/lớp khác), và câu hỏi "mẫu thiết kế/plan này còn đúng không, hay đang vá triệu chứng?". User quyết: (1) tiếp tục: sang vòng sửa 4-5 (leo thang model); hoặc (2) đổi hướng: dừng vòng sửa, sửa plan/thiết kế (qua `planner`, duyệt như bước 4 của `run`), ghi quyết định vào task; plan mới được duyệt thì bộ đếm vòng sửa đếm lại từ vòng 1 (review lại toàn bộ phạm vi theo plan mới). Cấm sửa "thêm một lần nữa" khi chưa hỏi user.
- **Vòng sửa 4-5 (leo thang, chỉ sau khi user chọn tiếp tục ở cổng thiết kế)**: giao `tdd` MỚI trên model mạnh hơn ít nhất một bậc so với model mặc định của `tdd` (cách chọn và đổi model: `references/nen-tang.md` mục "Chọn model", `references/claude-code.md`, `references/codex.md`, `references/opencode.md`, `references/deepseek.md`). Prompt nói rõ: "đã có <N> vòng sửa trước mà finding còn mở; bạn nhận việc này, đọc lịch sử các vòng sửa trong task file để biết đã thử gì rồi làm khác". Lý do: vòng lặp sống qua 3 vòng sửa thường nghĩa là người sửa không nhìn thấy vấn đề của chính mình; cần ngữ cảnh mới và năng lực cao hơn cùng lúc.
- **Mỗi vòng sửa**: agent chính ghi NGUYÊN VĂN report sửa của `tdd` kèm model đã dùng vào "Lịch sử review" của task (đây là bộ nhớ cho `tdd` mới ở vòng sau). Kiểm report có test tái hiện, lệnh đã chạy và output; rồi chạy bước 7, ghi `.devloopflow/errors/`, qua chốt chặn, rồi mới gọi kiểm lại.
- Finding mà lần kiểm lại báo "chưa sửa đúng" đi tiếp vòng sửa kế tiếp, KHÔNG tính là "lỗi lặp lần 2". "Lặp lần 2" chỉ là lỗi đã được xác nhận sửa đúng và đã ghi `.devloopflow/errors/`, rồi xuất hiện lại cùng nguyên nhân gốc: dừng và báo user.
- Agent chính không tự sửa finding trong phiên điều phối (giữ ngữ cảnh sạch, tránh sửa không qua review).

## .devloopflow/errors/ được đọc ở 6 thời điểm
1. Khám phá (bước 1).
2. Khi planner viết plan (bước 3).
3. Trước mỗi sub-task (bước 6, subagent `tdd`).
4. Khi fix lỗi do review/kiểm AC tìm ra (bước 8, 9, subagent `tdd`).
5. Trong code review (subagent code-reviewer).
6. Trong kiểm AC (subagent ac-verifier).

Cách đọc: đọc `.devloopflow/errors/INDEX.md` → chọn mọi lỗi trùng tag module, lớp (controller/service/repo/UI...) hoặc loại việc (auth, validation, db, test...) → mở và đọc ĐẦY ĐỦ file chi tiết (nguyên nhân gốc, cách fix, quy tắc phòng tránh), không chỉ dòng INDEX. Không chắc liên quan thì vẫn mở đọc.

## .devloopflow/MEMORY.md (bản đồ) và .devloopflow/memory/ (bộ nhớ của dự án)
- Do skill `reflect` ghi sau mỗi task xong (bước 10c của `run`) và skill `remember` ghi nhanh một điều user dặn (không cần task). Được commit; không secret.
- **`MEMORY.md` là BẢN ĐỒ, không chứa chi tiết** (mẫu `templates/MEMORY.md`): "Điểm vào dự án" (trỏ tới `devloopflow.md`, `errors/INDEX.md`, `review/backlog.md`, spec/plan/task) và các "Vùng" (module hoặc loại việc), mỗi vùng một bảng, mỗi bài học MỘT dòng: Id, Loại, Khi nào áp dụng, Quy tắc một câu mệnh lệnh, Số lần, đường dẫn `memory/M-<n>.md`.
- **Chi tiết nằm ở `.devloopflow/memory/`** (cùng cách tách với `errors/`): `M-<n>.md` mỗi bài học một file (mẫu `templates/memory-item.md`: loại, vùng, tag, khi nào áp dụng, quy tắc, vì sao, bằng chứng, số lần, ngày, trạng thái), `LOG.md` lịch sử thêm/sửa (mẫu `templates/memory-log.md`), `archive/` chứa file của bài học `hết hiệu lực`. Dòng ở bản đồ và file `M-<n>.md` phải khớp nhau.
- 4 loại: `Hay quên` (điều hay bỏ sót, lần sau kiểm gì), `Đã học được` (sự thật về dự án, có nguồn), `Ý của user` (cách user muốn, trích nguyên văn), `Quy trình` (chỗ làm chậm hoặc sai). Mẫu có mục "Cách đọc (dành cho agent)" ngay trong file.
- **Cách đọc để không nạp thừa:** đọc "Điểm vào dự án", chọn vùng khớp việc đang làm cộng vùng `Chung`, chỉ mở `memory/M-<n>.md` của dòng đã chọn khi cần bằng chứng. Không đọc cả thư mục `memory/`, không đọc `archive/` và `LOG.md` trừ khi user yêu cầu.
- **Giữ bản đồ ngắn:** bản đồ tối đa khoảng 60 dòng, mỗi vùng tối đa 10 dòng. Một bài học thuộc vùng gần nhất, không lặp ở hai vùng. Trước khi thêm dòng mới, `reflect` và `remember` phải: (1) gộp mục trùng ý vào mục cũ (tăng "Số lần", thêm bằng chứng vào `M-<n>.md`); (2) chuyển bài học `hết hiệu lực` sang `memory/archive/` và bỏ dòng của nó khỏi bản đồ (chuyển file, không xoá nội dung); (3) vùng quá 10 dòng thì đề xuất tách vùng hoặc gộp bài học cho user, chỉ làm sau khi user đồng ý. Ghi lại mọi việc vào `memory/LOG.md`.
- **Chuyển bản cũ:** nếu `MEMORY.md` còn cấu trúc cũ (bảng "Chỉ mục" và khối `### M-<n>` ở "Chi tiết" trong cùng một file), khi `reflect`, `remember` hoặc `init` chạy thì chuyển một lần: mỗi khối `### M-<n>` thành file `memory/M-<n>.md` (chép NGUYÊN VĂN các trường, thêm trường `vùng`; mục `hết hiệu lực` vào `memory/archive/`), mục "Lịch sử" thành `memory/LOG.md` (chép nguyên văn, thêm một dòng ghi việc chuyển), rồi viết lại `MEMORY.md` theo mẫu bản đồ với mỗi mục `có hiệu lực` một dòng; vùng lấy từ tag chính của mục, không rõ thì `Chung`. Không đổi chữ trong quy tắc, bằng chứng và lời user. Báo user số mục đã chuyển.
- Được đọc ở: agent chính (bước 0 của `run`; khi viết spec dùng mục "Ý của user" và "Đã học được" liên quan task), `planner` (để plan phủ điều hay quên và đúng ý user), `tdd` (để test phủ điều hay quên), `code-reviewer` (nhóm "Hay quên" là danh sách kiểm thêm; vi phạm thì ghi finding và dẫn id `M-<n>`). Còn lại: `spec-reviewer` (kiểm spec không trái ý user đã ghi), `ac-verifier` (mỗi mục "Hay quên" liên quan thành một case kiểm thêm), `explore` (đưa mục liên quan vào kết quả khám phá), `fix-verify` và `fix-backlog` (truyền cho `tdd`). Agent chính truyền path `MEMORY.md` (bản đồ) và, nếu đã chọn, path các `memory/M-<n>.md` liên quan; vai trò tự đọc bản đồ theo "Cách đọc".
- Khác `.devloopflow/errors/`: `errors/` ghi nguyên nhân gốc của MỖI lỗi đã sửa; `memory/` ghi bài học rộng hơn. Lỗi đã có file `errors/` thì bài học dẫn link, không chép lại.
- Mâu thuẫn: tài liệu dự án và code thắng bài học (có thể đã cũ); lời user trong phiên hiện tại thắng mục "Ý của user" cũ. Mục `hết hiệu lực` không áp dụng, được chuyển sang `archive/`, không xoá.

## Backlog lỗi nhẹ (`.devloopflow/review/backlog.md`, tách thành thư mục khi phình)
- **Mặc định một file** `.devloopflow/review/backlog.md` (mẫu `templates/backlog.md`: bảng "Tổng hợp" và khối `### B-<n>` ở "Chi tiết"), đủ cho dự án nhỏ. Id `B-<n>` tăng dần toàn dự án, không dùng lại.
- **Ngưỡng tách:** `backlog.md` quá 30 mục (mọi trạng thái) hoặc quá khoảng 300 dòng. Người ghi (agent chính ở bước 8 của `run`/`small-task`/`review-code` dùng rời, hoặc `fix-backlog`) kiểm ngưỡng TRƯỚC khi ghi mục mới và chuyển nếu đã quá.
- **Cách chuyển (một lần, cơ học, không đổi chữ):** (1) tạo `.devloopflow/review/backlog/` và `backlog/archive/`; (2) mỗi khối `### B-<n>` thành một file `backlog/B-<n>.md` theo `templates/backlog-item.md` (chép NGUYÊN VĂN các trường); mục `đã sửa` hoặc `bỏ` thì vào `backlog/archive/B-<n>.md`; (3) tạo `backlog/INDEX.md` theo `templates/backlog-index.md`, mỗi mục `chờ xử lý` một dòng (cột Chi tiết là path file của mục); (4) thay nội dung `backlog.md` bằng đúng ba dòng: tiêu đề, "Đã chuyển sang `backlog/INDEX.md` ngày <ngày>", "Mục `đã sửa` hoặc `bỏ` ở `backlog/archive/`"; (5) báo user số mục đã chuyển. Id mới = số lớn nhất trong `backlog/` và `backlog/archive/` cộng 1.
- **Sau khi chuyển:** mục mới ghi thành file `backlog/B-<n>.md` kèm một dòng ở `INDEX.md`. Mục xử lý xong (`đã sửa` hoặc `bỏ`): thêm dòng lịch sử vào file, chuyển file sang `backlog/archive/` và bỏ dòng khỏi `INDEX.md` (chuyển, không xoá nội dung).
- **Trạng thái và cách đếm tồn đọng:** ô Trạng thái của mỗi mục PHẢI đúng một trong `chờ xử lý`, `sửa một phần`, `đã sửa`, `bỏ` (không ghi thêm chữ vào ô; ví dụ "đã sửa (một phần: ...)" là sai, phải là `sửa một phần` và phần còn lại ghi ở "Lịch sử trạng thái"). Tồn đọng = `chờ xử lý` hoặc `sửa một phần`. Cách đếm (BẮT BUỘC, mọi skill đếm backlog): chỉ đếm theo ô của cột có tiêu đề `Trạng thái` trong từng DÒNG DỮ LIỆU của bảng "Tổng hợp" (`backlog.md`) hoặc bảng của `backlog/INDEX.md` (dòng bắt đầu bằng `| B-<n> |`, bỏ dòng tiêu đề và dòng `|---|`): xác định vị trí cột `Trạng thái` từ dòng tiêu đề của bảng, lấy đúng ô đó, cắt khoảng trắng, so khớp NGUYÊN ô với giá trị trạng thái — KHÔNG giả định trạng thái là ô cuối (bảng `backlog/INDEX.md` có thêm cột `Chi tiết` sau cột `Trạng thái`). Với `backlog.md`: tự kiểm số dòng dữ liệu = chờ xử lý + sửa một phần + đã sửa + bỏ; không khớp thì có ô trạng thái sai giá trị, liệt kê id của dòng đó thay vì đoán. Với `backlog/INDEX.md`: bảng chỉ có `chờ xử lý` hoặc `sửa một phần` (mục `đã sửa`/`bỏ` đã chuyển sang `archive/`), nên tồn đọng = tổng số dòng dữ liệu; ô nào không phải hai giá trị đó là sai, liệt kê id. TUYỆT ĐỐI không đếm số dòng hay số lần xuất hiện của cụm "chờ xử lý" trong file: cụm đó còn nằm ở tiêu đề, chú thích, khối "Chi tiết" và "Lịch sử trạng thái" nên sẽ đếm dư. Số báo cho user phải bằng đúng số mục liệt kê.
- **Cách đọc (mọi skill và vai trò đọc backlog):** có `backlog/INDEX.md` thì đọc nó (mọi dòng là `chờ xử lý`) và chỉ mở file `B-<n>.md` của mục cần; không có thì đọc bảng "Tổng hợp" của `backlog.md`. Không đọc `backlog/archive/` trừ khi user yêu cầu.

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
- Chỉ subagent `tdd` được sửa code và test của dự án; planner chỉ ghi `.devloopflow/plans/draft/<id>.md`; spec-reviewer và code-reviewer chỉ đọc; ac-verifier chỉ ghi trong `.devloopflow/verify/<id>/`.

## Giao subagent theo nền tảng
Plugin hỗ trợ Claude Code, Codex và OpenCode; dùng được với các dòng model Claude, OpenAI (Codex) và DeepSeek (DeepSeek không có CLI riêng: dùng như model provider qua Claude Code, Codex hoặc OpenCode). Xem `references/nen-tang.md` (chung, bảng mức model), `references/claude-code.md`, `references/codex.md`, `references/opencode.md`, `references/deepseek.md`. Mọi lần giao subagent đều phải truyền ĐƯỜNG DẪN TUYỆT ĐỐI của các file tài liệu mà vai trò đó cần (mục "Đường dẫn tài liệu" trong prompt), vì subagent không tự biết skill nằm ở đâu. Đường dẫn tuyệt đối tính từ thư mục chứa `SKILL.md` của skill đang chạy. Luôn chọn rõ model khi giao (trên Codex ghi cả `reasoning_effort`; trên OpenCode chọn đúng agent `dlf-*` đã cấu hình model theo mức): bỏ trống thì subagent kế thừa model đắt nhất của phiên (vai trò được nạp bằng nội dung `role.md` vào prompt, plugin không có thư mục `agents/` cho Claude Code/Codex); cách chọn ở `references/nen-tang.md` mục "Chọn model". Truyền thêm path `.devloopflow/MEMORY.md` (nếu có) và `.devloopflow/devloopflow.md` (nếu có) cho các vai trò cần (chi tiết ở từng skill).
