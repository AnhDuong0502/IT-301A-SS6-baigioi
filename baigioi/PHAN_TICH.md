# Phân tích và thiết kế: hoạt động mới nhất trước

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `latest_first_v1(events)` | `events` (`list`, các sự kiện xếp theo thời gian từ cũ tới mới) | Một `list` **mới** chứa toàn bộ sự kiện theo thứ tự từ mới nhất về cũ nhất (chèn vào đầu), `events` gốc giữ nguyên | **Bẫy 1:** `[]` $\rightarrow$ `[]`, `["X"]` $\rightarrow$ `["X"]`. **Bẫy 4:** luôn trả đối tượng `list` mới (`result is not events`) kể cả khi rỗng, không sửa `events`. Các sự kiện trùng tên vẫn giữ đủ số lần xuất hiện |
| `latest_first_v2(events)` | `events` (`list`, các sự kiện xếp từ cũ tới mới) | Một `list` **mới** chứa toàn bộ sự kiện theo thứ tự từ mới nhất về cũ nhất (duyệt chỉ số ngược và nối vào cuối), cùng kết quả với `v1` | **Bẫy 1 & 4:** giống `v1` (`[]` $\rightarrow$ list mới `[]`, không sửa `events`). **Bẫy 5:** chạy tuyến tính `O(n)`, xử lý `200.000` sự kiện trong vài chục mili-giây |
| `recent_message(events, k)` | `events` (`list[str]`), `k` (`int`, số sự kiện gần nhất cần hiển thị) | Chuỗi `str` dạng `"<m> hoạt động gần nhất: <sk_mới_1>, <sk_mới_2>, ..."` (sử dụng Giải pháp 2) | **Bẫy 3 (`k <= 0`):** trả `"Số sự kiện cần hiện phải lớn hơn 0."` (ưu tiên kiểm tra trước). **Bẫy 1 (`events` rỗng, `k > 0`):** trả `"Chưa có hoạt động nào."`. **Bẫy 2 (`k > len(events)`):** hiện toàn bộ và đếm theo số sự kiện thực tế `len(events)`. **Bẫy 4 & 5:** không sửa `events`, `200.000` sự kiện trả lời dưới 1 giây |

## 2. Giải pháp 1

Ý tưởng:
Duyệt tuần tự danh sách `events` từ đầu đến cuối (từ sự kiện cũ nhất đến mới nhất) và dùng `result.insert(0, event)` để chèn mỗi sự kiện vừa đọc lên vị trí đầu tiên của danh sách kết quả `result`. Sự kiện nào đọc sau (mới hơn) sẽ được đẩy lên đầu, đẩy toàn bộ các sự kiện cũ hơn lùi về phía sau 1 ô. Cách này đúng thứ tự nhưng mỗi lần chèn ở chỉ số `0` phải dịch tất cả phần tử hiện có trong `result` sang phải, dẫn tới chi phí bậc hai `O(n^2)`.

Minh họa trên ví dụ ở mục 1 (`events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]`):
- Bắt đầu: `result = []`
- Đọc `"Đặt GrabBike"`, chèn vào đầu: `["Đặt GrabBike"]` (dịch `0` phần tử)
- Đọc `"Thanh toán 25.000đ"`, chèn vào đầu: `["Thanh toán 25.000đ", "Đặt GrabBike"]` (dịch `1` phần tử)
- Đọc `"Đánh giá 5 sao"`, chèn vào đầu: `["Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]` (dịch `2` phần tử)
- Đọc `"Đặt GrabFood"`, chèn vào đầu: `["Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]` (dịch `3` phần tử)
- Đọc `"Nhận ưu đãi"`, chèn vào đầu: `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]` (dịch `4` phần tử)

Mã giả:
```plaintext
Hàm latest_first_v1(events):
    result = []
    shifted = 0
    Với mỗi event trong events:
        shifted = shifted + độ_dài(result)
        Chèn event vào vị trí 0 của result   // result.insert(0, event)
    Trả về result
```

## 3. Giải pháp 2

Ý tưởng:
Tạo danh sách rỗng `result = []`, sau đó dùng chỉ số `i` chạy ngược từ phần tử cuối cùng `len(events) - 1` về `0` (tức là đi thẳng từ sự kiện mới nhất về sự kiện cũ nhất) mà không dùng `reversed()`, `[::-1]` hay `list.reverse()`. Ở mỗi bước, nối trực tiếp `events[i]` vào **cuối** `result` bằng `result.append(events[i])`. Vì thêm vào cuối mảng động không làm xê dịch các phần tử đứng trước, mỗi bước chỉ tốn `O(1)` phân bổ đều và toàn bộ hàm chạy trong `O(n)`.

Minh họa trên ví dụ ở mục 1 (`events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]`, `n = 5`):
- Bắt đầu: `result = []`
- `i = 4` (`"Nhận ưu đãi"`), thêm vào cuối: `["Nhận ưu đãi"]` (dịch `0` phần tử)
- `i = 3` (`"Đặt GrabFood"`), thêm vào cuối: `["Nhận ưu đãi", "Đặt GrabFood"]` (dịch `0` phần tử)
- `i = 2` (`"Đánh giá 5 sao"`), thêm vào cuối: `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao"]` (dịch `0` phần tử)
- `i = 1` (`"Thanh toán 25.000đ"`), thêm vào cuối: `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ"]` (dịch `0` phần tử)
- `i = 0` (`"Đặt GrabBike"`), thêm vào cuối: `["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]` (dịch `0` phần tử)

Mã giả:
```plaintext
Hàm latest_first_v2(events):
    result = []
    shifted = 0
    append_ops = 0
    Cho i chạy từ độ_dài(events) - 1 giảm dần về 0:
        Nối events[i] vào cuối result        // result.append(events[i])
        append_ops = append_ops + 1
    Trả về result
```

## 4. Đo thời gian và số thao tác

*(Trong bảng dưới, cột số thao tác ghi rõ **số tham chiếu phải dịch** khi chèn; tổng số lượt chèn/nối phần tử của cả hai giải pháp đều là `n` lượt):*

| Kích thước (`n`) | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 (tham chiếu phải dịch `n(n-1)/2`) | Số thao tác GP2 (tham chiếu phải dịch / lượt `append`) |
|---|---|---|---|---|
| `25.000` | `0.0743` | `0.000550` | `312.487.500` tham chiếu dịch (+ `25.000` lượt chèn) | `0` tham chiếu dịch (`25.000` lượt `append`) |
| `50.000` | `0.3386` | `0.001430` | `1.249.975.000` tham chiếu dịch (+ `50.000` lượt chèn) | `0` tham chiếu dịch (`50.000` lượt `append`) |
| `100.000` | `4.5010` | `0.013808` | `4.999.950.000` tham chiếu dịch (+ `100.000` lượt chèn) | `0` tham chiếu dịch (`100.000` lượt `append`) |

Phiên bản Python và máy đo: Python 3.14.7 trên Windows 11 (`Windows-11-10.0.26300-SP0`), đo trung bình bằng `timeit`.

## 5. So sánh

| Tiêu chí | Giải pháp 1 (`insert(0, event)`) | Giải pháp 2 (duyệt chỉ số ngược + `append`) |
|---|---|---|
| Thời gian (Big-O) | `O(n^2)` (do tổng số tham chiếu bị dịch là `0 + 1 + ... + (n - 1) = n(n - 1) / 2`) | `O(n)` (mỗi lượt `append` tốn `O(1)` phân bổ đều, tổng `n` bước) |
| Bộ nhớ phụ (Big-O) | `O(n)` cho danh sách kết quả mới (không sửa `events`) | `O(n)` cho danh sách kết quả mới (không sửa `events`) |
| Kết quả đo | Tăng bùng nổ khi `n` gấp đôi (`0.074s` $\rightarrow$ `0.339s` $\rightarrow$ `4.501s` ở `100.000` sự kiện) | Rất nhanh và tăng tuyến tính (`0.00055s` $\rightarrow$ `0.00143s` $\rightarrow$ `0.01381s` ở `100.000` sự kiện, nhanh hơn > **325 lần**) |
| Dễ đọc, dễ bảo trì | Ngắn gọn, trực quan với danh sách nhỏ nhưng dễ gây thắt cổ chai hiệu năng ngầm | Rõ ràng, tường minh về chỉ số duyệt ngược `n - 1 .. 0`, dễ kiểm soát chi phí |
| Phù hợp với bối cảnh | Không phù hợp cho tài khoản doanh nghiệp `200.000` sự kiện (riêng `100.000` sự kiện đã mất `4.5 giây`, vượt xa giới hạn `1 giây`) | Rất phù hợp: đảo toàn bộ `200.000` sự kiện phục vụ cả màn hình "Hoạt động gần đây", bộ lọc và "Tải lịch sử" chỉ mất vài chục mili-giây (`<< 1 giây`) |

Giải pháp được chọn và lý do:
- Chọn **Giải pháp 2 (`latest_first_v2`)** để cài đặt cho `recent_message(events, k)`.
- **Lý do:** Cả hai giải pháp đều tốn cùng bộ nhớ phụ `O(n)` và bảo toàn nguyên vẹn nhật ký gốc `events`, nhưng Giải pháp 1 có độ phức tạp thời gian `O(n^2)` (phải dịch gần 5 tỷ tham chiếu ở mức `100.000` sự kiện, mất `4.501 giây` — và với `200.000` sự kiện sẽ phải dịch ~20 tỷ tham chiếu, vi phạm yêu cầu mở màn hình dưới `1 giây`). Ngược lại, Giải pháp 2 loại bỏ hoàn toàn việc dịch phần tử (`0` tham chiếu bị dịch), đạt thời gian `O(n)` (`0.0138 giây` cho `100.000` sự kiện), đáp ứng dư dả SLA `< 1 giây` của ứng dụng Grab cho tài khoản doanh nghiệp `200.000` sự kiện.

## 6. Chạy tay

Chạy tay trên nhật ký `events = ["A", "B", "C", "D"]` (`n = 4`):

| Bước | Giải pháp 1 (`insert(0, event)`) | Giải pháp 2 (duyệt ngược `i = 3 .. 0` + `append`) |
|---|---|---|
| Khởi tạo | `result = []` | `result = []` |
| Bước 1 | Đọc `"A"`, chèn đầu $\rightarrow$ `["A"]` (dịch `0` tham chiếu) | `i = 3` (`"D"`), nối cuối $\rightarrow$ `["D"]` (dịch `0` tham chiếu) |
| Bước 2 | Đọc `"B"`, chèn đầu $\rightarrow$ `["B", "A"]` (dịch `1` tham chiếu: `"A"`) | `i = 2` (`"C"`), nối cuối $\rightarrow$ `["D", "C"]` (dịch `0` tham chiếu) |
| Bước 3 | Đọc `"C"`, chèn đầu $\rightarrow$ `["C", "B", "A"]` (dịch `2` tham chiếu: `"B", "A"`) | `i = 1` (`"B"`), nối cuối $\rightarrow$ `["D", "C", "B"]` (dịch `0` tham chiếu) |
| Bước 4 | Đọc `"D"`, chèn đầu $\rightarrow$ `["D", "C", "B", "A"]` (dịch `3` tham chiếu: `"C", "B", "A"`) | `i = 0` (`"A"`), nối cuối $\rightarrow$ `["D", "C", "B", "A"]` (dịch `0` tham chiếu) |

Số tham chiếu phải dịch: giải pháp 1 là **`0 + 1 + 2 + 3 = 6`** tham chiếu, giải pháp 2 là **`0 + 0 + 0 + 0 = 0`** tham chiếu.
