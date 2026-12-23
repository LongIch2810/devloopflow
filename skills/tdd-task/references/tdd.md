# TDD cho từng sub-task

Kỷ luật chuyển thể từ `test-driven-development` của superpowers (obra/superpowers, MIT). Quy tắc viết test: `writing-good-tests.md` (cạnh file này).

## Hợp đồng gọi subagent `tdd`
- Khi gọi: mỗi sub-task ở bước 6, và mỗi lần fix finding review/kiểm AC ở bước 8, 9 (và lỗi user báo khi dùng rời).
- Agent chính truyền (đầy đủ, không rút gọn): path plan, path `.devloopflow/devloopflow.md` (nếu có), path `.devloopflow/MEMORY.md` (nếu có), id sub-task (hoặc finding nguyên văn kèm id), path task file, lệnh test/lint/typecheck/build (nếu dự án có) (gồm lệnh chạy TOÀN BỘ test dự án), path các file `.devloopflow/errors/` liên quan, `.devloopflow/errors/INDEX.md`, mục "Đường dẫn tài liệu" (path tuyệt đối của `tdd.md` và `writing-good-tests.md`). Không truyền lập luận của agent chính.
- Vòng sửa 1-3: `tdd` thường (gửi tiếp cho cùng subagent nếu nền tảng cho phép). Vòng sửa 4-5: `tdd` MỚI trên model mạnh hơn ít nhất một bậc, kèm path task file có lịch sử các vòng sửa trước và câu "đã có <N> vòng sửa trước mà finding còn mở; bạn nhận việc này" (xem `../../conventions/SKILL.md` mục "Vòng sửa và leo thang model").
- `tdd` trả report theo format trong mục "Output trả về" của `../role.md` (trạng thái XONG hoặc DỪNG, file đã đổi, output Red/Green nguyên văn cho từng AC, test đỏ của cả dự án, kiểm đột biến).
- Agent chính kiểm: mở file đã đổi, tự chạy lại test của sub-task và toàn bộ test dự án, đối chiếu report với plan, đọc test theo `writing-good-tests.md`. `tdd` không sửa plan, task file, `.devloopflow/approved/`, `.devloopflow/errors/`, không đụng git.

## Luật sắt
```
KHÔNG CÓ CODE PRODUCTION NẾU CHƯA CÓ MỘT TEST ĐỎ TRƯỚC
```
- Viết code trước test: xoá, làm lại từ test. Không giữ làm tham khảo, không "điều chỉnh", không nhìn lại. Xoá là xoá.
- Không ngoại lệ "chỉ lần này", "quá đơn giản", "đã chạy tay rồi".

## Trước khi bắt đầu sub-task
- Đọc lại mục "Lỗi cũ liên quan" của sub-task, mở lại các file `.devloopflow/errors/` được dẫn.
- Đụng module/lớp mới: đọc lại `.devloopflow/errors/INDEX.md`, mở thêm file liên quan; đọc cả mục liên quan trong `.devloopflow/MEMORY.md` nếu có.
- Ghi "Đã đọc errors: ..." vào task file.

## Vòng lặp cho mỗi AC
1. **RED**: viết MỘT test tối thiểu, MỘT hành vi, tên rõ (gắn AC), code thật. Trước khi viết thân test: gọi tên thay đổi production làm test fail; expected tính tay/literal.
2. **Xác minh RED (bắt buộc)**: chạy; test FAIL (không phải error), message đúng mong đợi, fail vì thiếu hành vi (không phải gõ sai). Pass ngay → đang test hành vi đã có, sửa test. Error → sửa lỗi, chạy lại đến khi fail đúng.
3. **GREEN**: code đơn giản nhất cho test pass. Không thêm tính năng, không refactor chỗ khác, không "cải thiện" ngoài test.
4. **Xác minh GREEN (bắt buộc)**: test pass; TOÀN BỘ test dự án pass (không chỉ file của mình, kể cả khi chỉ được giao một file); output sạch (không lỗi, không warning). Test fail → sửa code, không sửa test. Test khác fail → sửa ngay. Test đỏ nào cũng ghi tên trong report, kể cả không do mình gây ra.
5. **REFACTOR**: chỉ sau khi xanh. Bỏ trùng lặp, đặt lại tên, tách hàm phụ; không thêm hành vi; chạy lại test.
- Test của sub-task phải phủ các quy tắc phòng tránh từ `.devloopflow/errors/` liên quan.

## Quy ước
- Tên test gắn AC, ví dụ `test_ST2_AC1_tao_user_thanh_cong`; input và expected lấy đúng từ plan.
- Lỗi của code ĐÃ CÓ phát hiện trong lúc làm sub-task nhưng không thuộc AC đang làm: không tự sửa, ghi vào report cho agent chính.
- Cấm: `.only`, `.skip`, `xit`, `@pytest.mark.skip`, assert rỗng/luôn đúng, sửa test cho khớp code sai, sửa/xoá/skip test cũ.
- Mock ở biên chậm/ngoài (HTTP ngoài, giờ, email, thanh toán); không mock logic đang kiểm; không assert vào chính mock (xem `writing-good-tests.md`).
- Sub-task không áp dụng TDD (cấu hình, file sinh tự động, tài liệu, prototype bỏ đi): CHỈ khi plan đã ghi rõ kèm lệnh kiểm thay thế; plan không ghi thì DỪNG hỏi.
- Quy tắc testing của dự án (docs/CLAUDE.md) ưu tiên hơn file này.

## Fix lỗi (finding review/kiểm AC, lỗi user báo): cũng bằng TDD
Có bug thì viết test tái hiện đỏ trước, chạy theo chu trình TDD; test chứng minh bản sửa và chống hồi quy. KHÔNG BAO GIỜ sửa lỗi khi chưa có test.
- Mỗi finding/lỗi = 1 test tái hiện riêng (hoặc bổ sung case vào test hiện có), tên gắn id (`[R1-2]`, `[V1-1]`, `[B-1]`). Finding về tài liệu: ghi "không áp dụng" cho test tái hiện và nêu lệnh kiểm thay thế. Ngoại lệ: finding KHÔNG đổi hành vi (đặt tên, style, trùng lặp, code chết, tách hàm) không có test đỏ để viết — sửa là refactor dưới test xanh (chi tiết ở mục "Fix lỗi" dưới).
- RED: test tái hiện phải FAIL, và FAIL đúng lý do mô tả trong finding.
- Test tái hiện xanh ngay (không FAIL như finding mô tả) → DỪNG, không sửa code, không tự kết luận finding sai, không bỏ qua. Trả report DỪNG; agent chính báo user: id finding, nguyên văn finding, test đã viết (tên + file + input), output thật khi chạy, và hai khả năng (finding sai hoặc test chưa đúng). Chờ user quyết; quyết định ghi vào task. Chỉ dừng việc của finding đó: các finding khác vẫn xử lý nốt như bình thường, rồi trả MỘT report DỪNG nêu rõ finding nào xanh ngay và finding nào đã sửa.
- GREEN: sửa tối thiểu cho test xanh; rồi chạy TOÀN BỘ test dự án; REFACTOR. Không sửa, xoá, skip test cũ để cho pass.
- Dùng "Test tái hiện đề xuất" trong report của reviewer/ac-verifier làm điểm xuất phát; `tdd` tự chịu trách nhiệm viết test đúng.
- Dấu hiệu thiết kế sai (mỗi lần sửa lộ vấn đề mới ở chỗ khác; cần refactor lớn hơn phạm vi finding): không tự refactor ngoài phạm vi; sửa trong phạm vi được giao và ghi mục "Dấu hiệu thiết kế sai" trong report kèm bằng chứng. Sau vòng sửa 3 mà còn finding mở, agent chính DỪNG và hỏi user (cổng thiết kế, `../../conventions/SKILL.md`) trước khi sang vòng sửa 4; mục này là bằng chứng cho cuộc trao đổi đó.
- Finding KHÔNG đổi hành vi (đặt tên, style, trùng lặp, code chết, tách hàm): không có test đỏ để viết, nên sửa là refactor dưới test xanh. Chạy các test phủ đoạn code đó TRƯỚC (phải xanh), sửa, chạy lại SAU (phải xanh), ghi "không áp dụng test tái hiện: không đổi hành vi" kèm tên test bảo vệ và output hai lần chạy. Không có test nào phủ đoạn đó thì viết trước test đặc tả hành vi hiện tại (phải xanh ngay, đúng với code cũ) rồi mới refactor. Không dùng ngoại lệ này cho finding có đổi hành vi.
- Sau khi xanh mới ghi `.devloopflow/errors/` (agent chính, skill `record-error`) và cập nhật task.

## Kiểm đột biến (trước khi báo XONG)
Tự đột biến code production trong đầu: sai hằng số/tham số, sai nhánh, thiếu thay đổi trạng thái hoặc tác dụng phụ, trả về rỗng/mặc định, thiếu validate đầu vào xấu (0, rỗng, nil, không có quyền, sai định dạng). Mỗi đột biến thực tế phải làm ít nhất 1 test fail. Đột biến không test nào bắt: thêm test qua chu trình Red-Green, hoặc ghi "chưa được bảo vệ" vào report.

## Khi bí
| Vấn đề | Cách xử lý |
|---|---|
| Không biết test thế nào | Viết API mong muốn, viết assertion trước. Vẫn bí: DỪNG, hỏi qua agent chính |
| Test quá phức tạp | Thiết kế quá phức tạp, đơn giản hoá giao diện |
| Phải mock mọi thứ | Code ghép quá chặt, dùng dependency injection |
| Setup test quá lớn | Tách helper; vẫn phức tạp thì đơn giản hoá thiết kế |

## Sau sub-task (`tdd` trả output, agent chính ghi vào plan active và task file sau khi tự chạy lại test)
- Chạy test module liên quan và toàn bộ test dự án; chép nguyên output (hoặc path log) vào mục Tiến độ của plan active.
- Tick checkbox Red/Green/Refactor, cập nhật task file (file đã đổi theo sub-task).
- Không ghi "pass" nếu chưa chạy thật.
