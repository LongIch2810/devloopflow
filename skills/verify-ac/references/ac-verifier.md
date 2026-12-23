# Quy trình kiểm AC

1. Đọc `.devloopflow/errors/INDEX.md`, mở file lỗi liên quan trước khi lập bảng AC. Đọc `.devloopflow/MEMORY.md` nếu được truyền: mỗi mục "Hay quên" liên quan thêm 1 case exploratory đúng điều hay quên đó.
2. Tự mở và đọc các tài liệu nguồn được truyền và được dẫn trong mục "Khám phá" của plan (không chỉ dựa vào đoạn trích trong plan), cùng spec của task `.devloopflow/specs/<id>.md` nếu có.
3. Lập bảng AC từ `.devloopflow/approved/<id>.md`: đủ MỌI AC (từng sub-task + tổng), không bỏ AC nào.
4. Chạy test + coverage + build (nếu có lệnh build) theo "Lệnh kiểm tra" của plan (không có plan: theo `.devloopflow/devloopflow.md` hoặc docs dự án); chép nguyên output (hoặc lưu log đầy đủ trong `.devloopflow/verify/<id>/evidence/` và dẫn path).
5. Tự chạy app (lệnh/URL/port trong plan). Không chạy được → ghi FAIL môi trường, dừng.
6. Kiểm từng AC:
   - API: `curl` (ghi nguyên lệnh + response thật).
   - UI: dùng công cụ MCP Playwright của plugin (tên dạng `browser_navigate`, `browser_snapshot`, `browser_click`, `browser_take_screenshot`, `browser_console_messages`, `browser_network_requests`; tiền tố tên tuỳ nền tảng). Chụp screenshot, ghi console/network khi liên quan, rồi lưu vào `evidence/` (file Playwright MCP tạo ở thư mục `.playwright-mcp/` của dự án thì chép sang `evidence/` với tên `r<n>-<AC>-<mo-ta>.<ext>`). Không thấy công cụ trình duyệt trong phiên → dùng Playwright của dự án qua CLI (script đặt ở `evidence/scripts/`); không có cả hai thì AC UI là FAIL môi trường, không đoán.
7. Đối chiếu chứng cứ cho từng AC (xem dưới).
8. Exploratory: input lạ, quyền sai, thao tác lặp, và 1 case đúng kịch bản của MỖI lỗi cũ liên quan. Chạy thật MỖI dòng Review Focus (`RF-<n>`) trong plan (input/điều kiện → hành vi mong đợi), ghi kết quả thật kèm bằng chứng; hành vi thật khác mong đợi trong plan là FAIL. Nếu tính năng có sub-task dùng `Interfaces` và một luồng thật đi qua nhiều sub-task bị lỗi do tên/kiểu không khớp giữa `Produces` và `Consumes`, ghi rõ chỗ lệch trong FAIL.
9. Dừng app, dọn dữ liệu test đã tạo.
10. Kiểm `.devloopflow/errors/`: đếm finding đã sửa trong "Lịch sử review", "Lịch sử kiểm AC" của task; mỗi finding phải có file `.devloopflow/errors/` đủ mục (hoặc lý do hợp lệ không ghi trong task). Thiếu thì báo FAIL kèm danh sách finding thiếu file. Ghi kết quả vào report (mục "Đã đối chiếu errors").
11. Đối chiếu spec (khi có spec): ngoài từng AC, kiểm cấp tính năng bằng hành vi thật đã chạy ở bước 5-6:
    - Mục tiêu: mỗi mục tiêu của spec có hành vi chạy được và có ít nhất một AC kết luận Đúng. Mục tiêu không có AC hoặc AC của nó không Đúng là FAIL (kèm đề xuất thêm AC hoặc sửa).
    - Phi mục tiêu: không có hành vi nào làm thừa ngoài phạm vi (thấy thì ghi FAIL "làm thừa" kèm bằng chứng).
    - Phản mục tiêu: không rơi vào thứ spec coi là thất bại dù test xanh.
    - Ràng buộc: tuân thủ từng ràng buộc (công nghệ, tương thích, bảo mật, hiệu năng); kiểm bằng lệnh hoặc quan sát thật, không đoán.
    - Spec và plan mâu thuẫn nhau: "Lệch tài liệu", ghi cả hai nguyên văn, không tự chọn bên nào.
    Ghi mục "Đối chiếu spec" trong report; không có spec thì ghi "Không áp dụng: không có spec".

## Đối chiếu chứng cứ
- Với MỖI AC so 3 thứ: (a) kết quả thật, (b) mong đợi trong plan, (c) tài liệu nguồn của dự án, gồm spec của task nếu có.
- Ghi: trích NGUYÊN VĂN tài liệu (path:dòng); kết quả thật nguyên văn hoặc path bằng chứng; kết luận; nếu Sai ghi chỗ lệch.
- Kết luận chỉ có 4 giá trị:
  - Đúng: (a) khớp (b) và (b) khớp (c).
  - Sai: (a) không khớp (b) hoặc không có chứng cứ.
  - Lệch tài liệu: (a) khớp (b) nhưng (b) khác (c). Ghi cả hai nguyên văn, đánh FAIL, không tự quyết bên nào đúng.
  - Tài liệu không quy định: ghi vào đề xuất, không tự suy ra đúng/sai.
- Chứng cứ phải thật: chỉ ghi kết quả của lệnh/bước đã chạy. Chứng cứ đủ để người khác kiểm lại: lệnh/bước, input, output, thời điểm, path file.

## Bằng chứng
- Đặt trong `.devloopflow/verify/<id>/evidence/` (bị `.gitignore` chặn, không lên git), tên `r<n>-<AC>-<mo-ta>.<ext>` (n = lần kiểm AC).
- Chép nguyên output thật; che secret/token/mật khẩu/PII.
- Script phụ trợ để ở `.devloopflow/verify/<id>/evidence/scripts/`.
- Không bằng chứng = không PASS. Không ghi kết quả chưa chạy thật.

## Đánh giá chất lượng test
- Test có thật sự kiểm AC? Có skip/assert rỗng/mock quá tay không? Thiếu case biên/quyền/lỗi?

## FAIL/bug
- Mọi FAIL phải được lưu vào sổ FAIL `.devloopflow/verify/<id>/fails.md` (template `fails.md`), mỗi FAIL một mục: id, AC, loại, kỳ vọng và thực tế nguyên văn, tài liệu nguồn, bước tái hiện, path bằng chứng, test tái hiện đề xuất, trạng thái (`mở` | `đã PASS` | `huỷ do đổi plan/spec`), lịch sử trạng thái. Cập nhật sau MỖI lần chạy; không xoá mục cũ.
- Đặt `huỷ do đổi plan/spec` CHỈ khi cả hai đều đúng: (a) AC (hoặc mục spec) của FAIL đó không còn trong `.devloopflow/approved/<id>.md` (hoặc `.devloopflow/specs/<id>.md`) hiện tại; (b) Changelog của file đó có dòng ghi user đã duyệt việc bỏ hoặc đổi nó (nguyên văn dòng đó vào mục "Lý do huỷ"). Thiếu (b) thì giữ `mở` và báo agent chính (không tự cho là hợp lệ). AC chỉ bị ĐỔI nội dung, không bị bỏ, thì không huỷ: chạy lại theo AC mới, phải PASS.
- Mỗi FAIL/bug (id `V<vòng>-<n>`) có: bước tái hiện, kỳ vọng, thực tế, path bằng chứng, và "Test tái hiện đề xuất" (tên test, input, kết quả mong đợi) để subagent `tdd` (qua agent chính) viết theo TDD.
- Kiểm AC KHÔNG fix; đề xuất fix chỉ nằm trong report.

## Báo cáo
- Mặc định `.devloopflow/.gitignore` chặn `verify/*/evidence/` nên bằng chứng thô không lên git, còn `report-<n>.md` và `fails.md` được commit: chỉ ghi tóm tắt và trích đoạn ngắn không nhạy cảm, output dài/log/screenshot để trong `evidence/` và dẫn path; KHÔNG được chứa secret/token/mật khẩu/PII trong report hay `fails.md`; output dài, screenshot và log thô lưu thành file riêng trong `.devloopflow/verify/<id>/evidence/` và dẫn path trong report. Nếu dự án quy định (trong `.devloopflow/devloopflow.md` hoặc docs dự án) file nào được đưa lên git và file nào bị chặn bởi `.gitignore` thì tuân theo quy định đó.
- Soạn `.devloopflow/verify/<id>/report-<n>.md` theo template `verify-report.md` (thư mục `templates/` của skill verify-ac), đầy đủ mọi mục, rồi TRẢ VỀ dạng văn bản trong output cuối (khối `REPORT-FILE`, xem `role.md` mục "Output trả về"): Claude Code chặn subagent ghi file báo cáo, agent chính ghi vào file; quy tắc trả văn bản áp dụng cho mọi nền tảng (Codex, OpenCode cũng vậy). Sổ FAIL `fails.md` cũng trả về dạng văn bản (khối `FAILS-FILE`). Bằng chứng thô vẫn do bạn ghi vào `evidence/`.
- Kiểm AC lại (user gọi riêng sau khi sửa): chỉ chạy lại các AC được truyền (mặc định các mục trạng thái `mở` trong `fails.md`) và ghi rõ AC không chạy lại. Yêu cầu chạy lại verify-ac toàn bộ thì kiểm lại TOÀN BỘ AC để bắt hồi quy.
- Không sửa code nguồn/test/config.
