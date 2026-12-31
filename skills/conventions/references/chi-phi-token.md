# Tiết kiệm token và kiểm chứng chất lượng

## Áp dụng vào workflow

| Bước | Cách giảm chi phí | Bằng chứng cần có |
|---|---|---|
| Khám phá | Dùng model nhỏ cho tìm kiếm cơ học. Khoanh vùng bằng index, tên file, ký hiệu và vùng dòng. Mở các điểm gọi và module liên quan khi hành vi chưa rõ. | Đường dẫn, dòng và trích đoạn cần thiết đã đối chiếu với nguồn. |
| Spec và plan | Nạp yêu cầu nguyên văn, nguồn liên quan, quyết định đã duyệt và danh sách điều còn chưa biết. Dùng đường dẫn đến tài liệu mà agent có quyền đọc. Chép nguyên văn những phần mà skill yêu cầu. | Spec, plan, tiêu chí nghiệm thu và các cổng duyệt của luồng đang chạy. |
| TDD và sửa finding | Giao đúng phạm vi của sub-task. Khi gửi tiếp cho cùng agent, đưa finding còn mở, diff hoặc log mới cần xem, và đường dẫn tới bằng chứng. Trong lượt sửa sau, xem lại lần thử trước để chọn bước kiểm tra có thể cung cấp thêm dữ kiện. | Test đỏ đúng lý do, test xanh sau sửa và kết quả kiểm tra theo plan. |
| Review và kiểm AC | Bắt đầu với reviewer độc lập theo skill. Cung cấp plan đã duyệt, diff hoặc đường dẫn và lệnh kiểm cần thiết. Đọc rộng hơn khi diff có ảnh hưởng ngoài phạm vi dự kiến. | Finding dẫn đến file và dòng cụ thể, kết quả chạy lệnh, bằng chứng nghiệm thu cho từng AC. |

Giữ phần hướng dẫn và thứ tự đầu vào ổn định khi có quyền định dạng prompt. Đặt yêu cầu riêng của task và bằng chứng mới sau phần ổn định nếu công cụ hỗ trợ. Áp dụng cùng nguyên tắc khi lưu trạng thái để tiếp tục task: dùng file task, plan đã duyệt, lỗi còn mở và bằng chứng gốc làm điểm khởi đầu. Dùng cơ chế cache sẵn có của nhà cung cấp và quan sát lượt cache hit nếu nền tảng báo cáo.

## Đo trên task thật

So các task tương đương theo loại, phạm vi và rủi ro. Tính tổng input, cached input, output, số lượt model và vòng sửa của toàn task khi số liệu có sẵn. So với tỷ lệ nghiệm thu lần đầu, lỗi lọt qua review và lần phải mở lại task. Dùng cùng cách tính quota hoặc credits trong mỗi nhóm so sánh. Theo dõi số liệu sẵn có của công cụ để đo, không thêm lượt gọi model chỉ để đếm token.

Thử trước ở khám phá và lọc log. Giữ mức model cho plan, TDD, review và kiểm AC trong đợt đo đầu. Chỉ hạ tiếp một vai trò khi kết quả của nhóm task tương đương đạt cùng tiêu chuẩn nghiệm thu và chi phí tổng giảm.

## Nguồn

- Lingjiao Chen, Matei Zaharia và James Zou thử thích ứng prompt và chọn model theo truy vấn. LMSYS kiểm chứng định tuyến giữa model nhẹ và mạnh trên nhiều benchmark. Dùng kết quả để thiết kế cách phân vai rồi đo lại trên task của plugin. [FrugalGPT](https://arxiv.org/abs/2305.05176) · [RouteLLM](https://www.lmsys.org/blog/2024-07-01-routellm/)
- Anthropic mô tả nạp ngữ cảnh theo nhu cầu, định danh tài nguyên bằng đường dẫn và lọc đầu ra công cụ. [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents)
- Simon Willison dùng test đỏ và xanh để kiểm chứng agent đã thay đổi hành vi mong muốn. [Red/green TDD](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/)
- OpenAI mô tả cache theo phần đầu prompt trùng khớp và số liệu cached input. [Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
