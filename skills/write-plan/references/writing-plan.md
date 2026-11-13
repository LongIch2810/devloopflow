# Cách viết plan

> Tài liệu này do subagent planner đọc và áp dụng khi viết plan.

Tiêu chuẩn: agent khác chưa thấy cuộc trò chuyện, chỉ đọc plan + docs dự án, phải làm đúng mà không cần hỏi lại. Plan là ngoại lệ của "bullet ngắn": chi tiết, đầy đủ, nhưng trình bày bằng bullet/bảng, không văn xuôi lan man.

## Quy tắc ghi chép (bắt buộc)
- Ghi ĐẦY ĐỦ: không tóm tắt, không rút gọn, không cắt bớt, không bỏ mục nào của template. Mục không áp dụng: giữ tiêu đề, ghi "Không có" kèm lý do ngắn.
- Không bịa: chỉ dùng thông tin từ (a) tài liệu/code dự án có dẫn path (kèm số dòng), (b) câu trả lời của user, (c) kết quả lệnh đã chạy thật.
- Chưa có nguồn: ghi đúng "CHƯA CÓ NGUỒN" tại chỗ đó, hỏi user ở bước 2. Không trình duyệt khi còn "CHƯA CÓ NGUỒN".
- Quy tắc nghiệp vụ, message lỗi, tên field, lệnh, output: trích nguyên văn từng ký tự, dẫn nguồn.
- Lịch sử/changelog chỉ thêm, không xoá. Sửa file có sẵn thì giữ phần không liên quan.

## Quy tắc viết
- Cụ thể tuyệt đối: path file chính xác, tên hàm/class/biến, kiểu dữ liệu, giá trị mẫu. Cấm: "xử lý phù hợp", "tối ưu", "v.v.", "tương tự", "tuỳ chọn", "nếu cần", TBD, TODO.
- Mọi quy tắc nghiệp vụ, tên field, endpoint, bảng phải dẫn nguồn (path docs/code). Không bịa API/bảng không có trong docs.
- Mỗi sub-task độc lập kiểm thử được, đủ chi tiết cho 1 lượt TDD. Quá lớn thì tách tiếp.
- AC đo bằng giá trị cụ thể (input mẫu → output/status/message), không dùng từ cảm tính (nhanh, đẹp, hợp lý).
- Phủ AC cho: happy path, input sai/thiếu, quyền, biên, lỗi hệ thống.
- Mỗi AC (E2E-AC và ST-n.AC) nằm trên một dòng riêng, bắt đầu bằng checkbox `- [ ]`; AC PASS thì tick `[x]`, xong một AC mới xuống dòng AC kế tiếp. Không gộp nhiều AC vào một dòng.
- Mỗi AC ánh xạ ≥ 1 test có tên; mỗi test có input + expected output. Có bảng ma trận AC ↔ test.
- Mỗi sub-task nêu rõ:
  - File tạo/sửa (path) + thay đổi cụ thể trong từng file.
  - Chữ ký hàm/class.
  - DTO/schema: field, kiểu, bắt buộc?, ràng buộc, mặc định.
  - DB/migration: bảng, cột, index, rollback.
  - API: method, path, auth/quyền, request, response thành công, bảng mã lỗi + message.
  - Các bước xử lý đánh số theo thứ tự.
  - Bảng edge case: tình huống → hành vi mong đợi.
  - Ảnh hưởng tới code hiện có (ai gọi, cần sửa gì theo).
  - Tác dụng phụ (log, event, cache, gửi mail...).
- "Thiết kế tổng thể": luồng chính (bước đánh số/sơ đồ text), thành phần tham gia, quyết định thiết kế + lý do + phương án đã loại.
- "Ngoài phạm vi" rõ ràng; "Giả định" mỗi cái phải được user xác nhận ở bước 2 hoặc có nguồn.
- Sắp sub-task theo phụ thuộc, ghi `depends_on`.

## Interfaces giữa các sub-task
- Người làm một sub-task chỉ thấy sub-task của mình. Mỗi sub-task có khối `Interfaces`:
  - Consumes: mọi thứ lấy từ sub-task trước, ghi chữ ký chính xác (tên, tham số + kiểu, kiểu trả về).
  - Produces: mọi thứ sub-task sau sẽ dùng, cũng chữ ký chính xác.
- Tên và kiểu ở Consumes phải giống từng ký tự với Produces của sub-task nó phụ thuộc (ví dụ `clearLayers()` ở ST-3 mà ST-7 gọi `clearFullLayers()` là lỗi). Sub-task không dùng/không cung cấp gì thì ghi "Không có".

## Review Focus
- Sau khi có AC, đọc lại spec và tìm tối đa 5 input hoặc điều kiện mà spec ngụ ý nhưng chưa AC/test nào phủ và dễ làm hỏng phần mềm khi người dùng bình thường gặp (ví dụ upload ảnh: file 0 byte, đuôi `.jpg` nhưng nội dung không phải ảnh, hai lần upload cùng lúc). Spec im lặng về một input không có nghĩa input đó được phép làm chương trình hỏng.
- Mỗi dòng: input/điều kiện → hành vi mong đợi → test. Xếp theo khả năng gặp nhất. Mỗi dòng phải có test trong ma trận AC ↔ test, đặt ở sub-task sở hữu code đó.
- Hành vi mong đợi spec và tài liệu không quy định: ghi vào "Câu hỏi cho user", không tự bịa. Không tìm ra gì thì ghi "Đã kiểm, không có" kèm lý do (không bỏ trống).

## Tách sub-task
- Mỗi sub-task có test riêng chạy xanh mà không cần sub-task sau.
- Mỗi sub-task kết thúc ở trạng thái build/test xanh.
- Một sub-task = một mục tiêu; đụng nhiều lớp/module không liên quan thì tách.

## Mục bắt buộc của plan
Mục tiêu và bối cảnh; Khám phá; Lỗi cũ cần tránh (hoặc "Đã kiểm .devloopflow/errors/INDEX.md, không có lỗi liên quan"); Quyết định; Giả định; Phạm vi; Thiết kế tổng thể; Thay đổi dữ liệu; API contract tổng; AC tổng end-to-end; Review Focus; Sub-tasks (mỗi sub-task có Interfaces); Ma trận AC ↔ test; Rủi ro; Lệnh kiểm tra (lệnh thật của dự án); Câu hỏi mở (rỗng khi trình duyệt); Changelog plan; Kiểm tra sẵn sàng.

## Kiểm tra sẵn sàng (tick từng dòng trước khi trình duyệt; không tick được thì sửa plan)
- [ ] Không còn từ mơ hồ, TBD, TODO, "v.v.", "CHƯA CÓ NGUỒN"
- [ ] Mọi fact/quy tắc/field/endpoint có path nguồn hoặc nằm trong "Quyết định" của user; không có thông tin tự suy đoán
- [ ] Không có mục nào bị bỏ, rút gọn hoặc tóm tắt so với template
- [ ] Interfaces: mọi Consumes của một sub-task khớp đúng tên, tham số, kiểu trả về với Produces của sub-task nó phụ thuộc
- [ ] Review Focus: mỗi dòng có test trong ma trận AC ↔ test (hoặc ghi "Đã kiểm, không có")
- [ ] Mục "Câu hỏi mở" rỗng, mục "Giả định" đã được xác nhận
- [ ] Mỗi sub-task có: AC riêng đo được, plan chi tiết riêng, danh sách test có input/expected
- [ ] Mọi AC có ít nhất 1 test trong ma trận AC ↔ test; mọi test thuộc 1 AC
- [ ] Đủ AC cho happy path, input sai/thiếu, quyền, biên, lỗi hệ thống
- [ ] Mọi AC (E2E-AC-n và ST-n.AC-k) nằm trên một dòng riêng, bắt đầu bằng `- [ ]` (chưa làm thì để trống, không tick trước)
- [ ] File tạo/sửa liệt kê đủ (gồm test, migration, config, docs cần cập nhật)
- [ ] Đã đối chiếu .devloopflow/errors/ và ghi "Lỗi cũ cần tránh" (hoặc ghi rõ không có)
- [ ] Lệnh lint/typecheck/test/build/coverage/chạy app là lệnh thật của dự án
- [ ] Một agent khác đọc plan này có làm được mà không cần hỏi lại

## Ví dụ TỐT (AC + edge case + test)
Giả sử docs dự án `docs/api.md:42` ghi: "POST /api/users trả 409 với message `Email đã tồn tại` khi trùng email".
- [ ] ST-2.AC-3: Given đã có user `a@x.com`, When `POST /api/users` body `{"email":"a@x.com","password":"Abc12345"}`, Then status `409`, body `{"detail":"Email đã tồn tại"}` (nguồn: `docs/api.md:42`). Kiểm: integration.
- Edge case: email viết hoa `A@X.COM` khi đã có `a@x.com` → `409` cùng message (nguồn: `docs/api.md:45`).
- Test: `test_ST2_AC3_tao_user_trung_email_tra_409` — input: như AC; expected: status 409, `detail == "Email đã tồn tại"`, số dòng bảng `users` không đổi.

## Ví dụ XẤU (đừng làm)
- "Xử lý trùng email một cách phù hợp." — mơ hồ, không có status/message.
- "API tương tự các API khác, v.v." — tham chiếu mơ hồ, không có contract.
- "Trả lỗi 400 khi email trùng." — bịa status khi docs ghi 409, không dẫn nguồn.
- "Các test đều pass." — không kèm output thật.
- Rút gọn quy tắc nguồn thành "theo docs" thay vì trích nguyên văn.
