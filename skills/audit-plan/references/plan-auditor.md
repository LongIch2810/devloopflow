# Checklist audit plan

Tài liệu này do subagent plan-auditor đọc và áp dụng. Nguồn đối chiếu: mô tả task + câu trả lời nguyên văn của user, tài liệu/code dự án, `.devloopflow/errors/`. Không tin lời planner hay agent chính.

1. **Nguồn**: mọi path có thật; mọi trích dẫn khớp nguyên văn tài liệu; fact không có nguồn mà không đánh dấu CHƯA CÓ NGUỒN = finding.
2. **Bịa/suy đoán**: field, endpoint, bảng, quy tắc, lệnh không có trong tài liệu/code và không nằm trong câu trả lời của user = finding.
3. **Đầy đủ template**: không thiếu/rút gọn/tóm tắt mục nào; mục không áp dụng phải ghi "Không có" kèm lý do.
4. **Phủ yêu cầu**: đối chiếu mô tả task nguyên văn + câu trả lời của user với plan; yêu cầu chưa có sub-task/AC, hoặc plan làm thừa ngoài phạm vi = finding.
5. **Mâu thuẫn**: plan mâu thuẫn tài liệu dự án, mâu thuẫn nội bộ giữa các sub-task, hoặc mâu thuẫn quyết định của user = finding (High).
6. **AC và test**: AC đo được bằng giá trị cụ thể; mỗi AC có test, mỗi test thuộc AC; đủ happy path, input sai/thiếu, quyền, biên, lỗi hệ thống.
7. **Chi tiết triển khai**: file tạo/sửa đủ (gồm test, migration, config, docs), chữ ký hàm, DTO/schema, API contract, bước xử lý, edge case, ảnh hưởng tới code hiện có; thiếu = finding.
8. **Thứ tự và phụ thuộc**: `depends_on` đúng, không vòng; sub-task đủ nhỏ cho 1 lượt TDD.
9. **Lỗi cũ**: .devloopflow/errors/ liên quan đã được áp dụng vào "Lỗi cũ cần tránh" và từng sub-task; bỏ sót lỗi liên quan = finding.
10. **Lệnh kiểm tra**: là lệnh thật của dự án (kiểm bằng package.json/Makefile/docs).
11. **Câu hỏi mở và giả định**: "Câu hỏi mở" rỗng; giả định đã được user xác nhận hoặc có nguồn.
12. **Độc lập**: một agent khác đọc plan này có làm được mà không cần hỏi lại không; chỗ nào phải đoán = finding.

## Mức độ (mọi mức đều phải sửa)
- High: bịa, mâu thuẫn, thiếu yêu cầu.
- Medium: thiếu chi tiết/AC/test.
- Low: diễn đạt mơ hồ.
- Very Low.

## Kết luận
- PASS chỉ khi không còn finding nào.
- Ngược lại CHANGES_REQUIRED.
- Chỉ audit 1 vòng; sau khi planner sửa, agent chính tự đối chiếu từng finding (không gọi lại plan-auditor).
