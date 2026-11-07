# Quy trình kiểm AC

1. Đọc `.devloopflow/errors/INDEX.md`, mở file lỗi liên quan trước khi lập bảng AC.
2. Tự mở và đọc các tài liệu nguồn được truyền và được dẫn trong mục "Khám phá" của plan (không chỉ dựa vào đoạn trích trong plan).
3. Lập bảng AC từ `.devloopflow/approved/<id>.md`: đủ MỌI AC (từng sub-task + tổng), không bỏ AC nào.
4. Chạy test + coverage + build (nếu có lệnh build) theo "Lệnh kiểm tra" của plan (không có plan: theo `.devloopflow/devloopflow.md` hoặc docs dự án); chép nguyên output (hoặc lưu log đầy đủ trong `.devloopflow/verify/<id>/evidence/` và dẫn path).
5. Tự chạy app (lệnh/URL/port trong plan). Không chạy được → ghi FAIL môi trường, dừng.
6. Kiểm từng AC:
   - API: `curl` (ghi nguyên lệnh + response thật).
   - UI: Playwright + screenshot.
7. Đối chiếu chứng cứ cho từng AC (xem dưới).
8. Exploratory: input lạ, quyền sai, thao tác lặp, và 1 case đúng kịch bản của MỖI lỗi cũ liên quan.
9. Dừng app, dọn dữ liệu test đã tạo.
10. Kiểm `.devloopflow/errors/`: đếm finding đã sửa trong "Lịch sử review", "Lịch sử kiểm AC" của task (không tính "Lịch sử audit plan"); mỗi finding phải có file `.devloopflow/errors/` đủ mục (hoặc lý do hợp lệ không ghi trong task). Thiếu thì báo FAIL kèm danh sách finding thiếu file. Ghi kết quả vào report (mục "Đã đối chiếu errors").

## Đối chiếu chứng cứ
- Với MỖI AC so 3 thứ: (a) kết quả thật, (b) mong đợi trong plan, (c) tài liệu nguồn của dự án.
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
- Mọi FAIL phải được lưu vào sổ FAIL `.devloopflow/verify/<id>/fails.md` (template `fails.md`), mỗi FAIL một mục: id, AC, loại, kỳ vọng và thực tế nguyên văn, tài liệu nguồn, bước tái hiện, path bằng chứng, test tái hiện đề xuất, trạng thái (`mở` | `đã PASS`), lịch sử trạng thái. Cập nhật sau MỖI lần chạy; không xoá mục cũ.
- Mỗi FAIL/bug (id `V<vòng>-<n>`) có: bước tái hiện, kỳ vọng, thực tế, path bằng chứng, và "Test tái hiện đề xuất" (tên test, input, kết quả mong đợi) để subagent `tdd` (qua agent chính) viết theo TDD.
- Kiểm AC KHÔNG fix; đề xuất fix chỉ nằm trong report.

## Báo cáo
- Mặc định `.devloopflow/.gitignore` chặn `verify/*/evidence/` nên bằng chứng thô không lên git, còn `report-<n>.md` và `fails.md` được commit: chỉ ghi tóm tắt và trích đoạn ngắn không nhạy cảm, output dài/log/screenshot để trong `evidence/` và dẫn path; KHÔNG được chứa secret/token/mật khẩu/PII trong report hay `fails.md`; output dài, screenshot và log thô lưu thành file riêng trong `.devloopflow/verify/<id>/evidence/` và dẫn path trong report. Nếu dự án quy định (trong `.devloopflow/devloopflow.md` hoặc docs dự án) file nào được đưa lên git và file nào bị chặn bởi `.gitignore` thì tuân theo quy định đó.
- Ghi `.devloopflow/verify/<id>/report-<n>.md` theo template `verify-report.md` (thư mục `templates/` của skill verify-ac), đầy đủ mọi mục.
- Kiểm AC lại (user gọi riêng sau khi sửa): chỉ chạy lại các AC được truyền (mặc định các mục trạng thái `mở` trong `fails.md`) và ghi rõ AC không chạy lại. Yêu cầu chạy lại verify-ac toàn bộ thì kiểm lại TOÀN BỘ AC để bắt hồi quy.
- Không sửa code nguồn/test/config.
