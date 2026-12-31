# Nguồn và kiểm chứng cách chọn model Codex

## Nguồn chọn model và effort

- **GPT-6 Luna:** OpenAI hướng dẫn dùng Light / `low` cho việc nhỏ, tập trung và lặp lại. Trong DevLoopFlow, dùng cho tìm file, dò ký hiệu và đối chiếu cơ học. [Model selection](https://learn.chatgpt.com/docs/model-selection) · [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)
- **GPT-6.1 Terra:** ưu tiên với đầu vào trực quan và thao tác ứng dụng, như so screenshot, đọc sơ đồ hoặc kiểm trình duyệt theo checklist. Medium là điểm bắt đầu cho vai trò này. [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra)
- **GPT-6.2 Sol:** OpenAI chọn làm điểm bắt đầu cho coding thường lệ trong Codex. Medium là mặc định của DevLoopFlow cho thiết kế thông thường, TDD, review code và kiểm kỹ thuật. Dùng High khi có rủi ro hoặc bằng chứng cụ thể cần xét thêm. [Model selection](https://learn.chatgpt.com/docs/model-selection) · [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
- **GPT-6.3 Astra:** OpenAI mô tả vai trò coding phức tạp, chẳng hạn truy lỗi xuyên dịch vụ. DevLoopFlow bắt đầu ở Light / `low` khi người dùng đã duyệt bước đó. Medium cần được duyệt cho phần việc cần thêm suy luận. Đọc danh sách effort của tài khoản vì tùy chọn thay đổi theo gói và bề mặt. [Model selection](https://learn.chatgpt.com/docs/model-selection) · [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra)

Effort điều chỉnh ngân sách suy luận theo từng model. Cùng mức Medium, tổng token và số lượt chạy có thể khác nhau. Khi so hai cấu hình, chạy cùng đầu vào và test, kiểm exit code và tính cả input thường, input cache và output. [Reasoning models](https://developers.openai.com/api/docs/guides/reasoning) · [Bảng giá Codex](https://learn.chatgpt.com/docs/pricing)

## Thiết lập kiểm chứng

Ngày 31-12-2026, chạy trên ba lỗi hồi quy của dự án `dragon-tool-video` lấy từ bản sửa `2525e92`. Mỗi lượt có bản sao code riêng từ commit trước sửa và dùng test gốc lấy từ commit sửa. Chạy test trên bản trước sửa để xác nhận lỗi và trên bản sửa lịch sử để xác nhận bài kiểm. Sau đó dùng Codex CLI với một phiên mới cho mỗi cấu hình, cùng yêu cầu và test trong từng ca. Model chỉ được sửa file nguồn của ca đang kiểm. Đọc model, effort và token từ log của phiên, rồi chạy lại test bên ngoài lời tự báo cáo của agent. Credit ước tính theo giá Standard.

Các ca dưới đây kiểm tra **sửa code**, còn khuyến nghị cho lập plan, review độc lập và kiểm giao diện dựa trên tài liệu OpenAI và quy tắc của plugin. Astra giữ ở diện ngoại lệ theo chính sách quota của dự án.

| Ca hồi quy thật | Model / effort | Test mục tiêu | Token input + output | Credit ước tính | Thời gian |
|---|---|---:|---:|---:|---:|
| Nhỏ: escape dấu xuống dòng và dấu gạch trong phụ đề ASS | GPT-6 Luna / Low | 2/3 | 105.138 | 0,062 | 50 s |
| Nhỏ: escape dấu xuống dòng và dấu gạch trong phụ đề ASS | GPT-6.2 Sol / Medium | 3/3 | 141.235 | 1,245 | 66 s |
| Vừa: tốc độ Muse TTS theo độ dài voiceover và thời lượng cảnh | GPT-6.1 Terra / Medium | 6/6 | 148.072 | 0,780 | 61 s |
| Vừa: tốc độ Muse TTS theo độ dài voiceover và thời lượng cảnh | GPT-6.2 Sol / Medium | 6/6 | 283.858 | 2,062 | 90 s |
| Khó: tính tempo, đo thời lượng và ghép filter FFmpeg | GPT-6.2 Sol / Medium | 4/4 | 223.753 | 2,146 | 85 s |
| Khó: tính tempo, đo thời lượng và ghép filter FFmpeg | GPT-6.2 Sol / High | 4/4 | 413.308 | 4,030 | 141 s |

- **Nhỏ:** Luna/Low bỏ sót ca bảo toàn dấu gạch chéo. Sol/Medium qua ba test mục tiêu; hai cấu hình qua cả hai test đã có trước commit. Ba test mới về tempo hoặc khởi tạo Python trong cùng file test nhắm vào thay đổi khác của commit và vẫn đỏ ở hai bản sửa chỉ xử lý ASS.
- **Vừa:** Terra/Medium và Sol/Medium đều qua toàn bộ sáu test của compiler. Terra tốn ít hơn khoảng **62% credit** trong ca một module có hợp đồng và test rõ này. Dùng kết quả như căn cứ thử Terra cho bản sửa hẹp dưới test, sau đó tăng lên Sol khi bằng chứng còn thiếu.
- **Khó:** cả hai mức Sol đều qua toàn bộ tám test của suite. High dùng **15 lần gọi lệnh**, Medium dùng **8**, và High tốn khoảng **88% credit** hơn trong lần này. Bắt đầu Medium khi rủi ro được test che phủ và tăng theo lỗi còn mở hoặc độ bất định cụ thể.

Mỗi cấu hình chỉ chạy một lần trên từng ca. Tỷ lệ tiết kiệm mô tả các lần chạy đã đo. Cache, số lượt gọi và phạm vi đầu ra khác nhau giữa các phiên. Phân loại theo rủi ro và loại bằng chứng của task thật, rồi đo lại khi thay model, effort hoặc quy trình.
