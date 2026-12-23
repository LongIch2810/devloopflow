---
name: init
description: Khởi tạo devloopflow cho MỘT dự án cụ thể - khảo sát thật dự án (stack, cấu trúc, module, kiến trúc, lệnh, test, dữ liệu/API, quy ước) rồi tạo .devloopflow/devloopflow.md, và tạo AGENTS.md, CLAUDE.md nếu dự án chưa có. Chạy một lần sau khi cài plugin, chạy lại khi dự án đổi lớn. Initialize devloopflow by surveying the project.
argument-hint: "[update] (mặc định: tạo mới; có .devloopflow/devloopflow.md rồi thì tự chuyển sang cập nhật)"
---

# /devloopflow:init

Trên Codex, mỗi subagent `explorer` dùng `spawn_agent` với `fork_turns: "none"`, model dòng nhỏ (`luna`), `reasoning_effort: "high"` (model ID thật của đúng dòng đó trong danh sách model của phiên: `../conventions/references/codex.md`).

Trên Claude Code, mỗi subagent `explorer` dùng Agent tool với `subagent_type: "general-purpose"` và `model: "haiku"` (luôn truyền `model`, không để kế thừa model phiên).

Trên OpenCode, mỗi subagent `explorer` dùng công cụ `subagent` với `agent: "dlf-explorer"` (chưa cấu hình: `explore` hoặc `general`), `prompt` = nội dung `../explore/role.md` (bỏ frontmatter) + câu hỏi khảo sát; model chọn trong cấu hình agent theo mức nhỏ (`../conventions/references/opencode.md`). Dùng DeepSeek: dùng dòng `flash` (bản mới nhất), effort theo mức (nhỏ `low`, vừa `high`, mạnh `max`) theo `../conventions/references/deepseek.md`.

Input: `$ARGUMENTS`.

Bước 0: đọc `../conventions/SKILL.md` (quy tắc ghi chép: không bịa, mọi fact có path nguồn, ghi đầy đủ). Danh sách việc phải khảo sát: `references/khao-sat.md`. Template: `../conventions/templates/devloopflow.md` (cho `.devloopflow/devloopflow.md`), `templates/agents-md.md` (cho AGENTS.md/CLAUDE.md).

## Kết quả
1. `.devloopflow/devloopflow.md`: cấu hình riêng cho quy trình devloopflow (lệnh đầy đủ, cách kiểm AC, cách viết test, chỗ rủi ro, bản đồ tài liệu nguồn). Phần giới thiệu chung (dự án làm gì, stack, cấu trúc, module) nằm ở `AGENTS.md`/`CLAUDE.md`; `devloopflow.md` chỉ trỏ tới, không chép lại.
2. `AGENTS.md`: tạo CHỈ KHI chưa có. `CLAUDE.md`: tạo CHỈ KHI chưa có. Nội dung sinh từ kết quả khảo sát. File đã có thì chỉ đọc làm nguồn, KHÔNG sửa, KHÔNG ghi đè.
3. Bộ khung `.devloopflow/` đầy đủ (xem mục "Bộ khung `.devloopflow/`" bên dưới): thư mục, `.gitignore`, `errors/INDEX.md`, `review/backlog.md`, `MEMORY.md`, `memory/`. Thiếu thứ nào tạo thứ đó; có rồi thì giữ nguyên.

## Bộ khung `.devloopflow/` (init tạo đủ ngay từ đầu)
Thiếu thứ nào tạo thứ đó; có rồi thì GIỮ NGUYÊN, không ghi đè, không xoá. Thư mục rỗng đặt file `.gitkeep` để git theo dõi được. Chạy lại init (cập nhật) chỉ bổ sung thứ còn thiếu.
```
.devloopflow/
├── devloopflow.md          # cấu hình quy trình (lệnh, cách kiểm AC, cách viết test, chỗ rủi ro, bản đồ tài liệu nguồn; bước 6; mẫu ../conventions/templates/devloopflow.md)
├── .gitignore              # chặn verify/*/evidence/ (mẫu ../conventions/templates/devloopflow-gitignore)
├── MEMORY.md               # BẢN ĐỒ kinh nghiệm do reflect và remember ghi (mẫu ../conventions/templates/MEMORY.md; chỉ tiêu đề, hướng dẫn và "Điểm vào dự án")
├── memory/                 # mỗi bài học một file M-<n>.md, LOG.md, archive/ (.gitkeep; mẫu ../conventions/templates/memory-item.md, memory-log.md)
├── specs/                  # spec thiết kế, mỗi task 1 file (.gitkeep)
├── plans/
│   ├── draft/  active/  completed/   # mỗi thư mục có .gitkeep
├── approved/               # bản plan đã duyệt (.gitkeep)
├── tasks/
│   ├── active/  completed/                    # mỗi thư mục có .gitkeep
├── errors/
│   └── INDEX.md            # mẫu ../record-error/templates/INDEX.md
├── verify/                 # .gitkeep; evidence/ bên trong do ac-verifier tạo, bị .gitignore chặn
└── review/
    └── backlog.md          # mẫu ../conventions/templates/backlog.md (bảng rỗng); khi phình sẽ được tách thành thư mục backlog/ (INDEX.md + B-<n>.md + archive/), xem ../conventions/SKILL.md
```
- Tên thư mục lấy theo bộ khung trên; nếu `devloopflow.md` (mục "Thư mục làm việc devloopflow") ghi đường dẫn khác thì tạo theo đường dẫn đó.
- Các file `.gitkeep` rỗng; `INDEX.md`, `backlog.md` và `MEMORY.md` chỉ có tiêu đề và hướng dẫn, chưa có mục nào.

## Các bước
1. **Kiểm file đã có**: `.devloopflow/devloopflow.md`, `AGENTS.md`, `CLAUDE.md`, `README*`, `CONTRIBUTING*`. `.devloopflow/devloopflow.md` có rồi thì chế độ cập nhật: đọc hết, giữ mục user viết hoặc đã xác nhận, chỉ sửa mục lệch với dự án, ghi vào "Lịch sử cập nhật". Nếu có `.devloopflow.md` ở gốc dự án (file cũ của bản plugin trước): chuyển nội dung sang `.devloopflow/devloopflow.md`, rồi báo user tự xoá file cũ (skill không tự xoá).
2. **Khảo sát thật** theo `references/khao-sat.md`: đọc manifest, entry point, router/controller, model/schema, config, test, CI, docker, tài liệu. Dự án nhỏ thì tự làm. Dự án lớn hoặc monorepo thì giao nhiều subagent `explorer` chạy song song, mỗi agent một mảng (stack và build / cấu trúc và module / dữ liệu và API / test và CI / tài liệu và quy ước); input mỗi agent là câu hỏi khảo sát của mảng đó, cách giao: `../conventions/references/nen-tang.md` (OpenCode: xem `../conventions/references/opencode.md`).
3. **Đọc lại kiểm chứng**: kết quả subagent chỉ là gợi ý. Agent chính mở từng path, xác nhận file tồn tại và nội dung khớp; loại thứ không kiểm chứng được. Kiến trúc và vai trò module chỉ ghi khi đã đọc code hoặc tài liệu chứng minh.
4. **Lệnh**: lấy nguyên văn từ manifest, Makefile, README, CI. Chạy thử CHỈ lệnh an toàn (xem phiên bản, `--help`, danh sách test, typecheck, lint). Không chạy lệnh ghi DB, deploy, xoá dữ liệu, gọi dịch vụ ngoài có phí. Lệnh chưa chạy thì ghi "chưa chạy thử"; lệnh đã chạy thì chép output thật.
5. **Hỏi user MỘT LƯỢT** cho mọi mục `CHƯA CÓ NGUỒN` (mục đích dự án nếu không có README, cách chạy app/kiểm AC, môi trường, quy ước ngầm chưa viết ra). Câu trả lời ghi kèm "(user trả lời, <ngày>)". Không điền cho đủ.
6. **Ghi `.devloopflow/devloopflow.md`** theo template, đủ mọi mục (mục không áp dụng: giữ tiêu đề, ghi "Không có" kèm lý do). Không chép lại tổng quan, stack, cấu trúc, module vào file này: ghi path tới `AGENTS.md`/`CLAUDE.md` (mục 1). Thông tin chung khảo sát được nhưng `AGENTS.md` đã có thì không ghi lại; `AGENTS.md` còn thiếu thì liệt kê cho user ở bước 8, không sửa file đó. Tạo đủ bộ khung `.devloopflow/` (xem mục "Bộ khung `.devloopflow/`").
7. **Tạo `AGENTS.md` / `CLAUDE.md` nếu thiếu**, theo `templates/agents-md.md`:
   - Chưa có AGENTS.md: tạo, nội dung ngắn lấy từ kết quả khảo sát (dự án làm gì, stack, lệnh, cấu trúc chính, dữ liệu và API, quy tắc), trỏ về `.devloopflow/devloopflow.md` cho chi tiết quy trình.
   - Chưa có CLAUDE.md: tạo, gồm dòng `@AGENTS.md` (nếu AGENTS.md vừa tạo hoặc đã có) kèm ghi chú dành riêng cho Claude Code nếu có nguồn.
   - Đã có cả hai: không tạo gì; nếu thấy chỗ lệch với code thì liệt kê cho user, không tự sửa.
8. **Báo user** trong phiên: file nào đã tạo, file nào bỏ qua vì đã có, mục còn `CHƯA CÓ NGUỒN`, lệnh chưa chạy thử, chỗ AGENTS.md/CLAUDE.md đang có mà lệch với code.

## Bất biến
- Không bịa; không đoán stack hay kiến trúc từ tên thư mục hay tên dự án; mọi fact có path (kèm dòng nếu có).
- Không ghi secret/token/giá trị biến môi trường vào file; chỉ ghi TÊN biến từ `.env.example`.
- Không đụng git (không commit, không sửa `.gitignore` ở gốc dự án; chỉ tạo hoặc bổ sung `.devloopflow/.gitignore`); không sửa code dự án; chỉ ghi các file nêu ở "Kết quả".
- Phạm vi ghi của `init` gồm đúng ba nhóm: (1) ngoài `.devloopflow/` chỉ tạo `AGENTS.md` và `CLAUDE.md`, và chỉ khi dự án chưa có; không tạo `docs/`, `README`, `CONTRIBUTING`, `.gitignore` ở gốc hay bất kỳ file nào khác; (2) trong `.devloopflow/` nội dung thật chỉ viết vào `devloopflow.md`; (3) phần còn lại của bộ khung chỉ là khung rỗng (thư mục + `.gitkeep`, `.gitignore`, `errors/INDEX.md`, `review/backlog.md` và `MEMORY.md` chỉ có tiêu đề và hướng dẫn). Không ghi gì khác ngoài ba nhóm này.
- Không ghi đè file đã có của user (AGENTS.md, CLAUDE.md); `.devloopflow/devloopflow.md` có rồi thì chỉ cập nhật theo bước 1.
