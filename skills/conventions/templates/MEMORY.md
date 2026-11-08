# MEMORY: kinh nghiệm của dự án này
<!-- Bộ nhớ của dự án cho AGENT đọc. Do skill reflect và remember ghi. Cấu trúc cố định: bảng "Chỉ mục" (agent quét trước) + khối "Chi tiết" cho từng mục (mở khi cần). Mỗi mục có MỘT dòng ở Chỉ mục và MỘT khối ở Chi tiết, hai chỗ phải khớp nhau. Chỉ ghi điều có bằng chứng (task id, path:dòng, id finding, hoặc lời user nguyên văn). Không secret, token, mật khẩu, PII. Chỉ thêm hoặc cập nhật, không xoá; mục sai đổi sang `hết hiệu lực` kèm lý do và ngày. Lỗi đã sửa có nguyên nhân gốc thì ghi ở .devloopflow/errors/, ở đây chỉ dẫn link. File này được commit. -->

- Cập nhật lần cuối: <YYYY-MM-DD>
- Id `M-<n>` tăng dần trong toàn dự án, không dùng lại.

## Cách đọc (dành cho agent)
1. Đọc bảng "Chỉ mục". Bỏ dòng có trạng thái khác `có hiệu lực`.
2. Chọn dòng có `tag` khớp module, loại việc hoặc từ khóa của việc đang làm, hoặc có "Khi nào áp dụng" đúng với việc đang làm. Không chắc khớp thì chọn (đọc nhầm một mục rẻ hơn bỏ sót).
3. Với dòng đã chọn: mở khối `### M-<n>` ở "Chi tiết" khi cần bằng chứng hoặc lý do. Áp dụng "Quy tắc"; khi áp dụng thì dẫn id `M-<n>` trong plan, test, finding hoặc report.
4. Theo `loại`: `Hay quên` là danh sách kiểm bắt buộc (reviewer và ac-verifier kiểm, planner và tdd phủ); `Ý của user` coi như yêu cầu của user, trái nó thì hỏi user; `Đã học được` là sự thật về dự án (nguồn "user nói" thì kiểm lại bằng code khi dùng cho quyết định lớn); `Quy trình` điều chỉnh cách làm.
5. Mâu thuẫn với tài liệu dự án hoặc code: tài liệu và code thắng (mục có thể đã cũ), báo user. Mâu thuẫn với lời user trong phiên hiện tại: lời user thắng.

## Chỉ mục
| Id | Loại | Tag | Khi nào áp dụng | Quy tắc (một câu mệnh lệnh) | Số lần | Trạng thái |
|---|---|---|---|---|---|---|

<!-- Loại: Hay quên | Đã học được | Ý của user | Quy trình. Tag: module hoặc loại việc, cách nhau dấu phẩy. Trạng thái: có hiệu lực | hết hiệu lực. Ví dụ dòng: | M-1 | Hay quên | db, migration | khi sửa schema DB | Viết migration và đường lùi trước khi sửa model | 2 | có hiệu lực | -->

## Chi tiết
<!-- Mỗi mục một khối, đúng khuôn này:

### M-<n>
- loại: Hay quên | Đã học được | Ý của user | Quy trình
- tag: <tag1>, <tag2>
- khi nào áp dụng: <điều kiện kích hoạt cụ thể>
- quy tắc: <một câu mệnh lệnh, kiểm được>
- vì sao: <lý do ngắn>
- bằng chứng: <task id + path:dòng hoặc id finding; hoặc lời user nguyên văn trong ngoặc kép (ngày); hoặc "user nói" nếu chưa kiểm được trong code>
- số lần: <n>
- ghi lần đầu: <YYYY-MM-DD> (task <id> | không gắn task)
- cập nhật gần nhất: <YYYY-MM-DD>
- trạng thái: có hiệu lực | hết hiệu lực (<lý do>, <YYYY-MM-DD>)
-->

## Lịch sử (chỉ thêm, không xoá)
<!-- <YYYY-MM-DD> — task <id> | không gắn task — thêm M-<n>; cập nhật M-<n> (số lần <n>); M-<n> hết hiệu lực (<lý do>) -->
