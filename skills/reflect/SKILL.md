---
name: reflect
description: Sau khi task xong, đúc kết kinh nghiệm vào .devloopflow/MEMORY.md (bộ nhớ của dự án) - điều đã quên hoặc hay bỏ sót, điều đã học được, ý và cách làm user muốn, điều làm quy trình chậm hoặc sai - mỗi mục có bằng chứng và "lần sau làm gì", để các lần sau (planner, tdd, code-reviewer) tránh lặp và hiểu ý hơn. Nhận thêm ghi chú tự do của user (điều muốn plugin nhớ), kể cả không gắn task nào. Dùng rời cho task đã xong; cũng là bước 10c của /devloopflow:run. Record lessons learned into the project memory.
argument-hint: "[id task] [ghi chú: điều bạn muốn plugin nhớ]  (bỏ trống id: task đang ở bước 10)"
---

# reflect

Input: `$ARGUMENTS`: `<id task>` (nếu có), kèm ghi chú tự do của user (nếu có). Tách như sau: từ đầu tiên đúng dạng id (`YYYYMMDD-<slug>`) và có file trong `.devloopflow/tasks/` thì là id, phần còn lại là ghi chú. Không có id: có ghi chú thì ghi chú độc lập (không gắn task, xem mục "Ghi chú của user"); không có gì cả thì dùng task đang ở bước 10, không có thì hỏi user chọn.

Ví dụ: `/devloopflow:reflect 20260315-dang-nhap-email lần sau luôn hỏi tôi trước khi đổi schema` hoặc `/devloopflow:reflect đặt tên file test theo mẫu <tên>.spec.ts`.

Bước 0: đọc `../conventions/SKILL.md` (mục "MEMORY.md") và bản đồ `.devloopflow/MEMORY.md` (nếu có; chưa có thì tạo từ `../conventions/templates/MEMORY.md`). Còn cấu trúc cũ thì chuyển theo "Chuyển bản cũ" trong `conventions` trước khi ghi.

Mục đích: `MEMORY.md` là bộ nhớ của dự án. Mỗi task xong thì rút ra những gì đáng nhớ để lần sau làm đúng ý hơn. Khác `.devloopflow/errors/`: `errors/` ghi nguyên nhân gốc của MỖI lỗi đã sửa; `MEMORY.md` ghi bài học rộng hơn (điều hay bỏ sót, sự thật về dự án, cách user muốn làm). Lỗi đã có file `errors/` thì dẫn link, không chép lại.

## Các bước
1. **Thu thập chứng cứ của task** (chỉ đọc): task file (Lịch sử review, Lịch sử kiểm AC, mục Blocked), plan và Changelog plan, spec và Changelog spec, sổ `fails.md`, các mục trong `.devloopflow/review/backlog.md` (đã chuyển sang thư mục thì `backlog/INDEX.md`) có Task nguồn là task này, các file `errors/` ghi trong task, lời user nói trong phiên hiện tại (trích nguyên văn) và ghi chú user truyền vào lệnh (nếu có). Không dựa vào trí nhớ hay lập luận chưa có bằng chứng.
2. **Rút bài học theo 4 nhóm** (mỗi bài học phải trỏ được tới bằng chứng):
   - **Hay quên:** thứ planner, spec hay `tdd` bỏ sót mà review hoặc kiểm AC bắt được: finding Critical/High/Medium, "AC chưa phủ", "Case test thiếu", FAIL kiểm AC, plan hoặc spec phải đổi giữa chừng. Ghi dạng "lần sau kiểm gì".
   - **Đã học được:** sự thật về dự án phát hiện trong lúc làm mà tài liệu chưa ghi: bẫy khi chạy lệnh, quy ước ngầm, hành vi bất ngờ của module. Phải có nguồn (path:dòng hoặc lệnh + output thật).
   - **Ý của user:** quyết định, đính chính, sở thích của user về cách làm (cách đặt tên, mức chi tiết, thứ muốn hoặc không muốn). Chỉ ghi khi có lời user nguyên văn (ghi chú truyền vào lệnh, phiên hiện tại, hoặc đã ghi trong file); không suy ra ý user. Ghi chú truyền vào lệnh là nguồn đáng tin nhất vì user chủ động nói ra.
   - **Quy trình:** chỗ làm chậm hoặc sai: đi tới vòng sửa 3 trở lên, `blocked`, plan đổi, AC FAIL nhiều lần, nhiều lỗi nhẹ vào backlog. Kèm nguyên nhân thật và cách tránh.
3. **Lọc và gộp:**
   - Bỏ bài học không có bằng chứng, hoặc chỉ đúng một lần ngẫu nhiên và không dùng lại được.
   - Đối chiếu với `MEMORY.md` hiện có: trùng ý thì CẬP NHẬT mục cũ (tăng số lần, thêm task id làm bằng chứng), KHÔNG thêm mục mới. Mâu thuẫn với mục cũ thì ghi rõ cả hai và hỏi user mục nào đúng.
   - Mỗi mục phải có `khi nào áp dụng` và `quy tắc` (một câu mệnh lệnh) cụ thể và kiểm được. Không ghi cảm nghĩ chung chung ("cần cẩn thận hơn").
   - Không ghi secret, token, mật khẩu, PII, giá trị biến môi trường.
4. **Ghi** theo `../conventions/templates/MEMORY.md` (bản đồ) và `../conventions/templates/memory-item.md`: mỗi bài học mới là MỘT file `.devloopflow/memory/M-<n>.md` (đủ các trường của mẫu, gồm `vùng`) và MỘT dòng trong bảng của vùng đó ở `.devloopflow/MEMORY.md` (hai chỗ phải khớp nhau; vùng chưa có thì thêm tiêu đề `## Vùng: <tên>`). Bài học cập nhật: sửa file `M-<n>.md` và cột "Số lần" ở bản đồ. Mục sai hoặc hết hạn: đổi trạng thái `hết hiệu lực` kèm lý do và ngày, chuyển file sang `.devloopflow/memory/archive/` và bỏ dòng khỏi bản đồ (không xoá nội dung). Id `M-<n>` tăng dần, không dùng lại. Thêm một dòng vào `.devloopflow/memory/LOG.md` (tạo từ `../conventions/templates/memory-log.md` nếu chưa có), đổi "Cập nhật lần cuối" của bản đồ.
5. **Giữ bản đồ ngắn** (theo "Giữ bản đồ ngắn" trong `../conventions/SKILL.md`): bản đồ hơn khoảng 60 dòng, hoặc một vùng hơn 10 dòng: gộp mục trùng ý và chuyển mục `hết hiệu lực` sang `archive/` ngay (việc cơ học, ghi vào `LOG.md`); còn việc tách vùng hoặc gộp bài học khác ý thì đề xuất cho user, chỉ làm sau khi user đồng ý.
6. **Ghi vào task** (mục "Kinh nghiệm đã ghi"): các mục M-<n> đã thêm hoặc cập nhật, hoặc "Không có bài học mới" kèm lý do (ví dụ task thuận lợi, không finding, không đính chính). Task thuận lợi thì không bịa bài học cho đủ.
7. **Báo user** ngắn gọn: các mục vừa ghi (id, nhóm, một dòng), mục nào cập nhật từ mục cũ, mục nào cần user xác nhận (mâu thuẫn, ý user chưa chắc). User bảo bỏ hoặc sửa mục nào thì sửa theo đúng ý đó.

## Ghi chú của user (đầu vào chính, không chỉ task)
Mỗi ghi chú xử lý đúng như `../remember/SKILL.md` (cùng cách điền trường, hỏi một câu khi thiếu, gộp trùng, ghi); muốn dặn nhanh không cần task thì user dùng thẳng `/devloopflow:remember`. Các quy tắc dưới đây là phần bổ sung riêng cho `reflect`.
Ghi chú user truyền vào lệnh (hoặc trả lời câu hỏi "có điều gì bạn muốn plugin nhớ không" ở bước 10c) là nguồn trực tiếp nhất cho `MEMORY.md`, vì user nói ra điều mình muốn thay vì để plugin đoán.
- Ghi NGUYÊN VĂN lời user (trích trong dấu ngoặc kép) kèm ngày và task id (hoặc "không gắn task"); không diễn đạt lại ý user.
- Phân nhóm: cách user muốn làm việc hoặc muốn tránh thì vào "Ý của user"; "đừng quên kiểm X" thì vào "Hay quên"; sự thật về dự án user cho biết thì vào "Đã học được" (ghi rõ nguồn là "user nói", chưa có bằng chứng trong code; nếu kiểm được trong code thì thêm path:dòng).
- `quy tắc` và `khi nào áp dụng`: lấy đúng từ lời user. Ghi chú mơ hồ (không rõ áp dụng khi nào, cho module nào) thì hỏi user MỘT câu làm rõ trước khi ghi; không tự điền.
- `[tag]`: lấy từ module hoặc loại việc user nêu hoặc task đang xét; không rõ thì hỏi user.
- Ghi chú mâu thuẫn với mục cũ trong `MEMORY.md`: lời user mới thắng. Báo user mục cũ nào bị ảnh hưởng, rồi đổi mục cũ sang `hết hiệu lực` kèm lý do "user nói lại <ngày>" và dẫn id mục mới.
- Ghi chú độc lập (không gắn task): vẫn ghi vào `MEMORY.md`, không ghi vào task file; dòng "Lịch sử" ghi "không gắn task".
- Ghi chú chứa secret, token, mật khẩu hoặc PII: không ghi, báo user và đề nghị diễn đạt lại không có chúng.

## Bất biến
- Mọi mục có bằng chứng (task id + path:dòng hoặc id finding, hoặc lời user nguyên văn). Không bịa, không suy đoán ý user.
- Bản đồ `MEMORY.md` ngắn, dễ quét: một dòng cho mỗi bài học, theo vùng; chi tiết chỉ ở `memory/M-<n>.md`.
- Chỉ ghi trong `.devloopflow/MEMORY.md`, `.devloopflow/memory/` và task file; không sửa code, test hay tài liệu dự án (việc đó của `sync-docs`).
- Không đụng git.
