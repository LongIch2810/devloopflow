---
name: sync-docs
description: Sau khi task xong, cập nhật các tài liệu liên quan bị lỗi thời vì task (AGENTS.md, CLAUDE.md, README, tài liệu trong docs/, .devloopflow/devloopflow.md) - tìm câu nói sai hoặc thiếu so với code mới, đề xuất sửa kèm bằng chứng. `.devloopflow/devloopflow.md` (file của plugin) tự cập nhật rồi báo lại trước và sau; các tài liệu khác của dự án chỉ ghi sau khi user duyệt từng chỗ. Dùng rời cho task đã xong; cũng là bước 10b của /devloopflow:run. Update project docs made stale by a finished task, with user approval.
argument-hint: "[id task]  (bỏ trống: task đang ở bước 10)"
---

# sync-docs

Input: `$ARGUMENTS`: `<id task>` hoặc bỏ trống (dùng task đang ở bước 10; không có thì hỏi user chọn).

Bước 0: đọc `../conventions/SKILL.md` và `.devloopflow/devloopflow.md` (nếu có). Số bước nhắc trong file này là số bước của flow `../run/SKILL.md`.

Mục đích: tài liệu của dự án không được lỗi thời sau khi task đổi code. Đây là chỗ DUY NHẤT plugin được sửa tài liệu có sẵn của dự án (ngoài `.devloopflow/`), và chỉ từng chỗ user đã duyệt. Riêng `.devloopflow/devloopflow.md` là file của plugin nên được tự cập nhật (không chờ duyệt), nhưng phải báo lại từng chỗ đã sửa. Agent chính làm, không giao subagent viết (tài liệu không phải code production, nhưng vẫn phải duyệt).

## Các bước
1. **Thu thập thay đổi thật của task:** đọc task file (`.devloopflow/tasks/active/<id>.md` hoặc `completed/`), plan đã duyệt, spec, bảng "File đã thay đổi", và `git status`/`git diff --stat` (chỉ đọc, không đụng git). Từ đó lập danh sách những thứ đã đổi mà tài liệu có thể nhắc tới: lệnh, tên file/thư mục, endpoint, field, biến môi trường (chỉ tên), cấu hình, hành vi, module mới hoặc bị xoá, cách chạy test.
2. **Chọn tài liệu cần soát:** `AGENTS.md`, `CLAUDE.md`, `README*`, `CONTRIBUTING*`, các tài liệu trong mục "Khám phá" và "Tài liệu nguồn" của plan, tài liệu trong `docs/` có nhắc tới thứ vừa đổi (dùng Grep theo tên đã đổi), và `.devloopflow/devloopflow.md`. Với `devloopflow.md` soát từng mục theo thay đổi của task: lệnh mới hoặc đổi (mục 2), cách chạy app và kiểm AC (mục 3), helper hoặc cách viết test mới (mục 4), module nhạy cảm hoặc quy tắc migration mới (mục 5), tài liệu mới, bị xoá hoặc di chuyển (mục 6), thư mục làm việc (mục 7), loại dự án và bảng package (mục 1). Không soát tài liệu không liên quan tới thứ task đã đổi.
3. **Tìm câu lỗi thời:** với mỗi tài liệu, tìm câu nói sai hoặc thiếu so với code hiện tại. Mở code thật để xác nhận (path:dòng); lệnh thì chỉ chạy lệnh an toàn để kiểm (xem phiên bản, `--help`, danh sách test), chép output thật. Không chắc đúng sai thì KHÔNG đề xuất sửa: ghi vào câu hỏi cho user.
4. **Lập đề xuất** (đánh số, mỗi mục một chỗ sửa), chia hai nhóm: **(A)** `.devloopflow/devloopflow.md`: tự sửa ở bước 5 không cần chờ duyệt, vẫn lập mục D-<n> đầy đủ (trước, sau, bằng chứng) để báo lại; **(B)** mọi tài liệu khác: trình user MỘT lượt rồi DỪNG chờ duyệt:
   ```
   D-<n>: <path tài liệu>:<dòng>
   Hiện tại (nguyên văn): "<...>"
   Đề xuất (nguyên văn): "<...>"
   Bằng chứng: <path:dòng của code hoặc lệnh + output thật>
   Vì sao lỗi thời: <thay đổi nào của task>
   ```
   Tài liệu không có chỗ nào lỗi thời thì ghi "Không có tài liệu cần cập nhật" và sang bước 6.
5. **Nhóm A (`devloopflow.md`):** sửa ngay các chỗ đã kiểm chứng bằng code hoặc output thật, chưa chắc thì đưa sang nhóm B để hỏi user. **Nhóm B: chỉ sau khi user duyệt từng mục** (hoặc nói rõ "duyệt hết"): sửa đúng các chỗ đã duyệt, thay đổi nhỏ nhất đủ cho câu đúng. Không viết lại cả tài liệu, không đổi định dạng, không sửa chỗ ngoài đề xuất, không tạo tài liệu mới (trừ khi user yêu cầu rõ). Mục user từ chối hoặc không trả lời: bỏ qua, ghi lại.
   - Sửa `.devloopflow/devloopflow.md`: giữ mục user viết hoặc đã xác nhận (chỗ user đã sửa tay mà lệch code thì đưa sang nhóm B để hỏi), chỉ sửa chỗ lệch, đổi "Cập nhật lần cuối", thêm dòng vào "Lịch sử cập nhật" (ngày, mục đã đổi, task id), cùng quy tắc chế độ cập nhật của `../init/SKILL.md`. Báo user từng chỗ đã sửa (trước, sau); user bảo hoàn lại thì sửa lại đúng ý.
   - Sửa `AGENTS.md`/`CLAUDE.md`: chỉ chỗ lệch với code, giữ giọng văn và cấu trúc của file.
6. **Ghi vào task** (mục "Cập nhật tài liệu"): từng mục D-<n> với kết quả `đã sửa` (path:dòng sau khi sửa) / `user từ chối` / `bỏ qua` kèm ngày; hoặc "Không có tài liệu cần cập nhật". Báo user ngắn gọn: tài liệu nào đã sửa, tài liệu nào chưa.

## Bất biến
- KHÔNG sửa tài liệu của dự án (`AGENTS.md`, `CLAUDE.md`, README, `docs/`...) khi chưa được user duyệt đúng chỗ đó. Im lặng hay khen không phải là duyệt. Ngoại lệ duy nhất: `.devloopflow/devloopflow.md` (file của plugin) tự cập nhật, chỉ chỗ đã kiểm chứng, và phải báo lại trước/sau.
- Chỉ sửa câu đã kiểm chứng bằng code hoặc output thật; không suy đoán, không bịa. Không ghi secret, token, giá trị biến môi trường (chỉ tên biến).
- Không sửa code hoặc test của dự án; không đụng git (không commit, không push).
- Không sửa `.devloopflow/approved/`, spec đã duyệt, hay plan: đó là hồ sơ của task, đổi qua quy trình duyệt của `run`.
- Tài liệu và code mâu thuẫn nhau mà không rõ bên nào đúng: hỏi user, không tự chọn.
