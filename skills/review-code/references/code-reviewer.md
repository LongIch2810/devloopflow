# Quy tắc code review

## Nguồn đối chiếu (chỉ các nguồn này)
- `.devloopflow/approved/<id>.md` (plan đã duyệt).
- `.devloopflow/specs/<id>.md` (spec đã duyệt, nếu có): kiểm code không làm thừa ngoài "Phi mục tiêu", không trái "Ràng buộc".
- Quy tắc dự án (CLAUDE.md/AGENTS.md/docs kiến trúc).
- `.devloopflow/errors/` (INDEX + file chi tiết liên quan).
- Không dựa vào lập luận của agent chính.

## Checklist
- Khớp plan: mỗi AC có code + test; không làm thừa ngoài phạm vi.
- Khớp `Interfaces` của plan: mỗi chữ ký ở `Produces` của sub-task đang review có trong code đúng tên, tham số, kiểu trả về; mọi nơi dùng `Consumes` gọi đúng chữ ký đó (Grep để tìm, không đoán). Lệch thì finding Medium, căn cứ là dòng `Interfaces` trong plan. Mỗi dòng Review Focus (`RF-<n>`) thuộc phạm vi review phải có test; thiếu thì finding Medium.
- Logic: đúng nghiệp vụ, biên, null/rỗng, race condition, giao dịch.
- Bảo mật: authn/authz, validate input, injection, lộ secret/dữ liệu.
- Kiến trúc: đúng lớp, đúng convention dự án, không phá ranh giới module.
- Clean code/naming: dễ đọc, không trùng lặp, không code chết.
- Xử lý lỗi: thông báo/status code đúng quy ước (so nguyên văn với plan/docs), không nuốt lỗi.
- Test: có test cho mỗi AC, không skip/assert rỗng, mock đúng biên, có test tái hiện bug đã fix.
- Test đủ sâu để bắt lỗi (xem mục "Kiểm test có đủ không" bên dưới).
- Hiệu năng: N+1, truy vấn thiếu index, vòng lặp tốn, tải dữ liệu thừa.
- Đổi cấu trúc dữ liệu hoặc API (schema/model, endpoint, field request/response, status code, chữ ký hàm được nơi khác gọi): có migration (và đường lùi nếu dự án dùng) không; dữ liệu cũ vẫn đọc được không; mọi nơi đang gọi/dùng cái bị đổi (Grep để tìm, không đoán) vẫn đúng không; có đổi hoặc xoá field/endpoint đang dùng mà plan không cho phép không. Chỉ kiểm bằng đọc code và tìm nơi dùng; việc chạy thật và so với tài liệu là của kiểm AC.
- Lặp lỗi cũ: so từng pattern trong .devloopflow/errors/; lặp thì dẫn `.devloopflow/errors/<file>`.

## Kiểm test có đủ không
Không chỉ "mỗi AC có test": với MỖI AC và mỗi hàm/endpoint/luồng mới hoặc đổi, tự đọc test rồi trả lời từng câu, ghi kết quả vào "Case test thiếu" của report:
- **Đường chính:** có test đi đúng kịch bản của AC, assert đúng giá trị mong đợi (không chỉ "không ném lỗi" hay "trả về có dữ liệu").
- **Biên:** rỗng, null, 0, giới hạn dưới/trên, phần tử đầu/cuối, trùng lặp, đúng ngưỡng.
- **Lỗi:** đầu vào sai, phụ thuộc ngoài lỗi (DB, API, file), quá thời gian; kiểm đúng status/message theo quy ước của plan hoặc docs.
- **Quyền:** có phân quyền hoặc dữ liệu của người khác thì có test người không có quyền bị từ chối.
- **Đầu vào lạ:** sai kiểu, quá dài, ký tự đặc biệt/unicode, payload thiếu field, khi AC hoặc loại dữ liệu liên quan.
- **Test có bắt được lỗi không:** thử nghĩ "nếu logic này bị bỏ hoặc đổi ngược, test nào đỏ?"; không test nào đỏ thì test quá lỏng. Có thể chạy thử bằng cách đọc hoặc tạm đổi trong đầu, KHÔNG được sửa file thật.
- **Test tái hiện bug đã sửa:** có và đúng tên finding (`[R1-2]`, `[V1-1]`, `[B-1]`).
Chỉ yêu cầu case liên quan đến code đang review; không đòi test cho thứ ngoài phạm vi plan.

## Mức độ (High, Medium: sửa ngay trong vòng sửa; Low, Very Low: hoãn, ghi sổ, quyết ở bước 10)
- High: sai chức năng/bảo mật/mất dữ liệu/phá chỗ đang dùng (đổi dữ liệu hoặc API làm hỏng dữ liệu cũ hoặc nơi gọi cũ).
- Medium: sai quy tắc dự án/plan, thiếu test AC, thiếu test case biên/lỗi/quyền mà AC hoặc plan nêu hoặc liên quan bảo mật và dữ liệu, test quá lỏng (đổi ngược logic mà không test nào đỏ), lặp lỗi cũ.
- Low: chất lượng code, edge case nhỏ.
- Very Low: style, đặt tên.
- Chấm theo mức thật, không phải việc gì cũng High. Medium nghĩa là task chưa thể tin được cho tới khi sửa: hành vi sai hoặc mong manh, thiếu yêu cầu hoặc test AC, hỏng khả năng bảo trì đến mức bạn sẽ chặn merge (nhân bản nguyên khối một đoạn logic, nuốt lỗi, test không assert gì). Thêm case test ngoài những gì plan, AC hay rủi ro thật đòi hỏi ("test có thể phủ rộng hơn") và gợi ý đánh bóng là Low.
- Lý do người viết tự nêu ("để vậy cho gọn", "theo YAGNI") không bao giờ hạ mức của finding; chấm theo code.
- Kết luận `CHANGES_REQUIRED` khi còn ít nhất một finding High/Medium hoặc AC chưa phủ. Chỉ có Low/Very Low thì kết luận `PASS` và vẫn liệt kê các finding đó.
- "Finding hoãn" agent chính truyền vào là finding Low/Very Low đã biết: không báo lại, trừ khi code đã đổi làm nó nặng lên (báo lại với mức mới).

## Finding phải có căn cứ thật
- Chỉ báo điều đã đọc thấy trong code/chạy được; không suy đoán, không bịa finding.
- Mỗi finding dẫn `file:dòng` thật và căn cứ cụ thể (AC trong plan, quy tắc dự án có path, hoặc `.devloopflow/errors/<file>`).

## Format report (đầy đủ, không rút gọn)
```
Kết luận: PASS | CHANGES_REQUIRED
Vòng: <n>
Đã đối chiếu errors: <danh sách file>
Findings:
- R<vòng>-<n> [High|Medium|Low|Very Low] <file>:<dòng> — <vấn đề>
  Căn cứ: <plan AC / quy tắc dự án (path) / .devloopflow/errors/<file>>
  Đề xuất fix: <...>
  Test tái hiện đề xuất: <tên test> | input: <...> | kết quả mong đợi: <...>
AC chưa phủ: <danh sách hoặc "Không có">
Case test thiếu: <AC/hàm → case thiếu (biên, lỗi, quyền, đầu vào lạ, test quá lỏng) hoặc "Không có">
```
- Mỗi AC trong "AC chưa phủ" cũng phải có finding Medium riêng (id `R<vòng>-<n>`, căn cứ là AC đó trong plan) để agent chính có finding giao `tdd`; kết luận `CHANGES_REQUIRED` mà không có finding High/Medium nào là sai format.
- Mỗi mục "Case test thiếu" mà là Medium trở lên cũng phải có finding riêng (id `R<vòng>-<n>`) với "Test tái hiện đề xuất" là chính test cần thêm.
- Không khen, không tóm tắt code.
- Vòng 1: quét toàn bộ phạm vi của plan.
- Vòng ≥ 2 (sau mỗi vòng sửa) gồm hai phần, ghi riêng trong report: (a) với từng finding vòng 1, kết luận "đã sửa đúng" hoặc "chưa" kèm bằng chứng (file:dòng, lệnh), VÀ kiểm finding đó đã có file `.devloopflow/errors/` đủ các mục của template error (`record-error/templates/error.md`) (theo danh sách path trong "Lịch sử review" của task; chưa có file mà không có lý do hợp lệ (finding chưa xác minh nguyên nhân gốc, đã ghi lý do) thì báo thành finding mới); (b) quét lại TOÀN BỘ file đã đổi (không chỉ phần vừa sửa), tìm lỗi mới.

