# Viết test tốt

Chuyển thể từ `writing-good-tests` của superpowers (obra/superpowers, giấy phép MIT).

**Đọc file này khi:** viết hoặc sửa test, thêm mock, thêm hàm dọn dẹp/helper cho test.

## Tổng quan

Một test tồn tại để bắt một chỗ hỏng cụ thể. Hai nguyên tắc chi phối mọi thứ:

```
1. Mỗi test gọi được tên cái hỏng nó bắt
2. Mỗi test chạy thứ thật
```

TDD nghiêm ngặt tạo ra cả hai một cách tự nhiên: test viết trước và đã thấy fail trên code thật thì đã chứng minh nó fail được; chỉ khi phụ thuộc thật chậm hoặc ở ngoài mới đáng dùng mock.

## Nguyên tắc 1: Gọi tên cái hỏng

Trước khi viết thân test, trả lời: **thay đổi production nào sẽ làm test này fail, và thay đổi đó là một bug hay một quyết định?** Test chỉ xứng đáng tồn tại khi bắt được: nhánh sai, thiếu tác dụng phụ, sai tham số, ca biên, hợp đồng bị phá.

**Tính expected độc lập.** Dùng literal và fixture tính tay; test dạng bảng với giá trị `want` literal là hình thức ưu tiên. Expected do chính code đang test (hoặc helper của nó) tính ra sẽ pass bất kể code làm gì:

```typescript
// ❌ Assert phản chiếu: cùng một builder tính cả hai vế, luôn đúng
const expected = buildSearchQuery({ tag: 'urgent' });
expect(buildSearchQuery({ tag: 'urgent' })).toBe(expected);

// ✅ Literal tính tay
expect(buildSearchQuery({ tag: 'urgent' })).toBe('tag:"urgent"');
```

**Không viết "change detector".** Nếu chỉ những quyết định cố ý mới làm test fail (giá trị một hằng số, câu chữ chính xác của message, cấu trúc private), test sẽ kêu khi thiết kế lại và ngủ quên khi có bug. Test hành vi phụ thuộc vào quyết định đó: không phải `expect(MAX_RETRIES).toBe(5)` mà là "một lời gọi thất bại được thử lại 5 lần và lần thứ 6 không bao giờ xảy ra".

**Hành vi, không phải văn bản.** Assert rằng một script hay file cấu hình chứa đúng một dòng chỉ chứng minh nguồn là nguồn. Chạy script với đầu vào có kiểm soát rồi assert output, tác dụng phụ hoặc exit code. Văn bản dành cho người đọc không cần test.

**Code của bạn, không phải framework.** Test hợp đồng mà code của bạn đưa ra ở biên: route bạn đăng ký, query bạn phát ra, payload bạn tạo. Cơ chế của thư viện bên dưới là test của chủ thư viện (ví dụ kinh điển: assert router gọi handler đã đăng ký thì đó là test của framework). Khi hành vi upstream làm bạn bất ngờ, viết MỘT test đặc tả hẹp nêu rõ giả định đó. Cùng ranh giới đó áp dụng trong code của bạn: constructor, getter, hằng số, hàm chuyển tiếp thuần chỉ đáng test khi chúng validate, chuẩn hoá, đặt mặc định, suy diễn, ép buộc hoặc gây tác dụng phụ; không thì assert kết quả đầu tiên mà người dùng thấy và phụ thuộc vào chúng.

### Cổng kiểm tra

```
TRƯỚC khi viết thân test:
  Gọi tên thay đổi production làm test này fail.

  Không gọi được tên         → thiết kế lại quanh một hành vi quan sát được
  "Văn bản nguồn đã đổi"     → chạy artifact và assert tác dụng của nó
  Chỉ quyết định cố ý        → change detector; test hành vi phụ thuộc quyết định

  Xác nhận expected được tính KHÔNG dùng code đang test.
  NẾU nó dùng lại logic hay helper của code:
    thay bằng literal hoặc fixture tính tay
```

## Nguyên tắc 2: Chạy thứ thật

**Mock không đáng được assert.** Assert vào mock pass khi mock có mặt và fail khi mock vắng: nó chẳng nói gì về thành phần thật. Assert hành vi của thành phần thật; nếu thứ bạn đang kiểm là mock thì bỏ mock hoặc xoá assert.

```typescript
// ✅ Hành vi thật
expect(screen.getByRole('navigation')).toBeInTheDocument();

// ❌ Sự tồn tại của mock
expect(screen.getByTestId('sidebar-mock')).toBeInTheDocument();
```

**Mock đúng tầng.** Học hết tác dụng phụ của phương thức thật trước khi thay nó; mock phần chậm hoặc ở ngoài, giữ nguyên thật những gì test phụ thuộc. Không chắc thì chạy test với cài đặt thật trước và quan sát điều gì thực sự cần xảy ra.

```typescript
// ❌ Mock nuốt mất việc ghi config mà phát hiện trùng lặp cần đọc
vi.mock('ToolCatalog', () => ({
  discoverAndCacheTools: vi.fn().mockResolvedValue(undefined)
}));

// ✅ Chỉ mock phần khởi động server chậm; việc ghi config vẫn thật
vi.mock('MCPServerManager');
```

**Làm cho double cụ thể.** Khi tham số, số lần gọi hoặc thứ tự là một phần của hợp đồng, hãy assert chúng: fake nhận bất cứ thứ gì thì chẳng kiểm chứng gì. Mỗi nhánh (thành công, lỗi, dữ liệu sai định dạng) có fixture hoặc spy riêng để nhánh sai không thể thoả expectation.

**Phản ánh dữ liệu thật đầy đủ.** Mock toàn bộ cấu trúc như ngoài đời, mọi field đã được tài liệu hoá, không chỉ field test đọc. Mock thiếu field âm thầm hỏng khi code phía sau đọc field bị bỏ: test pass mà tích hợp hỏng.

**Lớp production chỉ chứa phương thức production.** Dọn dẹp chỉ test cần thì để trong test utilities, không để thành `destroy()` trên lớp production. Tự hỏi: phương thức này chỉ test gọi? Lớp này có sở hữu vòng đời của tài nguyên đó không? Trả lời sai → chuyển sang test utility.

**Ưu tiên thành phần thật hơn mock phức tạp.** Khi phần dựng mock lớn hơn logic test, mock thiếu phương thức mà thành phần thật có, hoặc test vỡ mỗi khi mock đổi, chuyển sang test tích hợp với thành phần thật.

### Cổng kiểm tra

```
TRƯỚC khi thêm mock hay helper cho test:
  Liệt kê tác dụng phụ của phương thức thật; giữ thật những cái test
  phụ thuộc, mock tầng chậm/ngoài bên dưới chúng.

  Phản hồi của mock phản ánh đủ cấu trúc thật.

  Phương thức chỉ test gọi → để trong test utilities, không để trong production.

  Sắp assert vào chính mock?
    Bỏ mock hoặc xoá assert.
```

## Test đi cùng cài đặt

Chu trình TDD (test đỏ, cài đặt tối thiểu, refactor) chính là nghĩa của "hoàn thành". Giao những test mà hành vi cần, và chỉ những test đó: code tầm thường và văn bản cho người đọc không cần test; test viết cho đủ quy trình tốn chi phí bảo trì mãi mãi.

## Kiểm đột biến

Trước khi xong, tự đột biến code production trong đầu; với mỗi đột biến thực tế phải có ít nhất một test fail:

- Sai hằng số hoặc tham số
- Sai nhánh xử lý
- Thiếu thay đổi trạng thái hoặc tác dụng phụ
- Trả về rỗng hoặc mặc định
- Thiếu validate cho đầu vào 0, rỗng, nil, không có quyền, sai định dạng

Đột biến không test nào bắt nghĩa là hành vi chưa được bảo vệ, hoặc test là tautology.

## Tra nhanh

| Khi bạn... | Hãy |
|---|---|
| Viết test bất kỳ | Gọi tên cái hỏng nó bắt: một bug, không phải một quyết định |
| Dựng expected | Tính tay; không bao giờ dùng chính code đang test |
| Test script hoặc tài liệu | Chạy nó; không bao giờ grep văn bản của nó |
| Muốn test phụ thuộc bên thứ ba | Test hợp đồng ở biên của bạn, không test cơ chế đã có tài liệu của họ |
| Muốn assert vào phần tử bị mock | Test thành phần thật, hoặc bỏ mock |
| Sắp mock một phương thức | Học tác dụng phụ của nó; mock tầng chậm/ngoài |
| Dựng phản hồi mock | Phản ánh đầy đủ cấu trúc thật |
| Cần dọn dẹp chỉ test dùng | Để trong test utilities |
| Thấy phần dựng mock phình to | Chuyển sang test tích hợp với thành phần thật |
| Xong một file test | Chạy kiểm đột biến |

## Dấu hiệu cảnh báo

- Setup và assertion dùng chung một object, đảm bảo bằng nhau
- Test chỉ fail được qua panic, crash, hoặc thiếu selector
- Test fail ở mọi thay đổi cố ý, không bao giờ fail khi hỏng ngoài ý muốn
- Expected bị giấu sau vòng lặp, builder hay helper
- Test grep văn bản nguồn, hoặc assert một ký hiệu đã xoá vẫn không quay lại
- Test vẫn còn ý nghĩa nếu chỉ còn framework
- Test tồn tại cho đủ coverage, không kiểm tác dụng phụ hay kết quả nào
- Assertion kiểm test ID kiểu `*-mock`, hoặc fail khi bạn bỏ mock
- Một phương thức chỉ được gọi từ file test
- Phần dựng mock chiếm hơn nửa test, hoặc bạn không giải thích được vì sao cần mock
- Mock "cho chắc"
