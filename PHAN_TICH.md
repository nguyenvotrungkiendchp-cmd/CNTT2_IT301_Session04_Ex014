# phân tích và thiết kế mã xác thực theo bộ đếm
## 1 input / output\
| hàm | đầu vào (kiểu dữ liệu) | trả về khi hợp lệ | trả về trong các bẫy |
| `otp_value_v1(seed counter mod)` | ba số nguyên `int` với `counter >= 0` và `mod >= 1` | số nguyên `int` là phần dư của `seed` mũ `counter` chia cho `mod` | `counter = 0` trả về `1` khi `mod > 1` còn `mod = 1` trả về `0` kể cả khi `counter = 0` còn `seed > mod` vẫn tính đúng nhờ lấy dư từng bước còn `counter` lớn từ `1000` trở lên sẽ lỗi `recursionerror` |
| `otp_value_v2(seed counter mod)` | ba số nguyên `int` với `counter >= 0` và `mod >= 1` | số nguyên `int` là phần dư của `seed` mũ `counter` chia cho `mod` | `counter = 0` trả về `1` khi `mod > 1` còn `mod = 1` trả về `0` kể cả khi `counter = 0` còn `seed > mod` vẫn tính đúng còn `counter` `5000` hay `1000000000` đều trả kết quả tức thì |
| `otp_message(seed counter mod)` | ba số nguyên `int` gồm `seed` `counter` `mod` | chuỗi `str` dạng `mã xác thực lần <counter>: <6 chữ số>` | `counter < 0` trả về `bộ đếm không hợp lệ` còn `mod < 1` hoặc `mod > 1000000` trả về `cấu hình thiết bị không hợp lệ` còn các bẫy khác trả về chuỗi `6` chữ số đúng |
## 2 giải pháp 1 (đệ quy giảm bộ đếm đi 1)
ý tưởng: để tính `seed` mũ `counter` chia dư cho `mod` ta quy bài toán về tính `seed` mũ `counter - 1` chia dư cho `mod` rồi lấy kết quả đó nhân với `seed % mod` và chia lấy dư cho `mod` lặp lại quá trình giảm dần `counter` cho tới khi chạm điểm dừng `counter = 0` thì trả về `1` hoặc nếu `mod = 1` thì trả về `0` ngay từ đầu
minh họa trên ví dụ ở mục 1 với `seed = 7` `counter = 3` `mod = 1000000`:
- gọi `v1(7 3 1000000)` chờ `v1(7 2 1000000)` rồi nhân `7` lấy dư
- gọi `v1(7 2 1000000)` chờ `v1(7 1 1000000)` rồi nhân `7` lấy dư
- gọi `v1(7 1 1000000)` chờ `v1(7 0 1000000)` rồi nhân `7` lấy dư
- gọi `v1(7 0 1000000)` chạm cơ sở trả về `1` sau đó quay lên tính `1 * 7 = 7` rồi `7 * 7 = 49` rồi `49 * 7 = 343` và in ra `000343`
mã giả:
```
hàm otp_value_v1(seed counter mod):
    nếu mod == 1 trả về 0
    nếu counter == 0 trả về 1
    prev = otp_value_v1(seed counter - 1 mod)
    trả về (prev * (seed % mod)) % mod
```
ba câu hỏi kiểm tra và độ sâu call stack lớn nhất:
- trường hợp cơ sở có đúng và dừng được không: đúng vì khi `mod = 1` hàm trả về `0` ngay và khi `counter = 0` hàm trả về `1`
- bước đệ quy có tiến gần tới trường hợp cơ sở không: có vì mỗi lần gọi lại thì `counter` giảm đi `1` nên chắc chắn sẽ về `0`
- giả sử lời gọi con trả về kết quả đúng thì kết quả hiện tại có đúng không: đúng vì `(a * b) % mod = ((a % mod) * (b % mod)) % mod`
- độ sâu call stack lớn nhất là `counter + 1` tức `o(counter)` nên khi `counter` khoảng `1000` trở lên sẽ bị tràn ngăn xếp
## 3 giải pháp 2 (lũy thừa nhị phân dùng vòng lặp)
ý tưởng: thay vì nhân từng bước một ta tách số mũ `counter` theo dạng nhị phân bằng vòng lặp chia đôi `counter` ở mỗi bước nếu `counter` lẻ thì nhân dồn cơ số `base` vào biến kết quả `result` rồi luôn bình phương `base` và lấy phần dư theo `mod` để số trung gian không vượt quá `mod * mod`
minh họa trên ví dụ ở mục 1 với `seed = 7` `counter = 3` `mod = 1000000`:
- khởi tạo `result = 1` `base = 7`
- vòng 1 `counter = 3` lẻ nên `result = (1 * 7) % 1000000 = 7` rồi `base = 49` và `counter = 1`
- vòng 2 `counter = 1` lẻ nên `result = (7 * 49) % 1000000 = 343` rồi `base = 2401` và `counter = 0`
- kết thúc vòng lặp trả về `343` và in ra `000343`
mã giả:
```
hàm otp_value_v2(seed counter mod):
    nếu mod == 1 trả về 0
    result = 1
    base = seed % mod
    khi counter > 0:
        nếu counter % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        counter = counter // 2
    trả về result
```
ba câu hỏi kiểm tra và độ sâu call stack lớn nhất: giải pháp này dùng vòng lặp `while` không dùng đệ quy nên không có lời gọi lồng nhau và độ sâu call stack luôn là `1` tức `o(1)`
## 4 đo thời gian và số lời gọi
| kích thước | giải pháp 1 (micro giây) | giải pháp 2 (micro giây) | số lời gọi gp1 | số lời gọi gp2 |
| `100` | `9` | `1` | `101` | `1` (`7` vòng lặp) |
| `200` | `26` | `1` | `201` | `1` (`8` vòng lặp) |
| `400` | `59` | `1` | `401` | `1` (`9` vòng lặp) |
| `800` | `120` | `1` | `801` | `1` (`10` vòng lặp) |
| `1000000` | lỗi tràn stack | `2` | không chạy được | `1` (`20` vòng lặp) |
| `1000000000` | lỗi tràn stack | `3` | không chạy được | `1` (`30` vòng lặp) |
phiên bản python và máy đo: `python 3 14 0` chạy trên cpu `intel core i5 11400h 2 70 ghz`
## 5 so sánh
| tiêu chí | giải pháp 1 | giải pháp 2 |
| thời gian (big-o) | `o(counter)` | `o(log counter)` |
| bộ nhớ phụ kể cả call stack (big-o) | `o(counter)` | `o(1)` |
| kết quả đo | tăng tuyến tính lên `120` micro giây ở `800` và lỗi ở `1000` | gần như tức thì chỉ `1` đến `3` micro giây ngay cả ở `1000000000` |
| dễ đọc dễ bảo trì | rất ngắn và trực quan với người mới | ngắn gọn rõ ràng dễ hiểu |
| phù hợp với bối cảnh | không phù hợp vì lỗi tràn stack và quá chậm | rất phù hợp vì chạy nhanh và tốn ít bộ nhớ trên máy yếu |
giải pháp được chọn và lý do: chọn giải pháp 2 (`otp_value_v2`) cho `otp_message` vì từ bảng so sánh giải pháp 2 có độ phức tạp thời gian `o(log counter)` chỉ mất khoảng `3` micro giây cho bộ đếm `1` tỷ và bộ nhớ phụ `o(1)` không tốn call stack nên không bao giờ gặp `recursionerror` rất phù hợp với thiết bị phần cứng yếu của momo
## 6 chạy tay
chạy tay với `seed = 3` `counter = 13` `mod = 1000`
| bước / lời gọi | giải pháp 1 (đệ quy `counter` và giá trị quay lên) | giải pháp 2 (`counter` `result` `base` ở mỗi vòng) |
| bước 1 | gọi `counter = 13` quay lên trả về `(441 * 3) % 1000 = 323` | `counter = 13` lẻ nên `result = 3` rồi `base = 9` và `counter = 6` |
| bước 2 | gọi `counter = 12` quay lên trả về `(147 * 3) % 1000 = 441` | `counter = 6` chẵn nên `result = 3` giữ nguyên rồi `base = 81` và `counter = 3` |
| bước 3 | gọi `counter = 11` quay lên trả về `(49 * 3) % 1000 = 147` | `counter = 3` lẻ nên `result = (3 * 81) % 1000 = 243` rồi `base = 561` và `counter = 1` |
| bước 4 | gọi `counter = 10` quay lên trả về `(683 * 3) % 1000 = 49` | `counter = 1` lẻ nên `result = (243 * 561) % 1000 = 323` rồi `base = 721` và `counter = 0` |
| bước 5 | gọi `counter = 9` quay lên trả về `(561 * 3) % 1000 = 683` | dừng vòng lặp trả về `323` |
| bước 6 | gọi `counter = 8` quay lên trả về `(187 * 3) % 1000 = 561` | |
| bước 7 | gọi `counter = 7` quay lên trả về `(729 * 3) % 1000 = 187` | |
| bước 8 | gọi `counter = 6` quay lên trả về `(243 * 3) % 1000 = 729` | |
| bước 9 | gọi `counter = 5` quay lên trả về `(81 * 3) % 1000 = 243` | |
| bước 10 | gọi `counter = 4` quay lên trả về `(27 * 3) % 1000 = 81` | |
| bước 11 | gọi `counter = 3` quay lên trả về `(9 * 3) % 1000 = 27` | |
| bước 12 | gọi `counter = 2` quay lên trả về `(3 * 3) % 1000 = 9` | |
| bước 13 | gọi `counter = 1` quay lên trả về `(1 * 3) % 1000 = 3` | |
| bước 14 | gọi `counter = 0` chạm cơ sở trả về `1` | |
tổng số phép nhân: giải pháp 1 tốn `13` phép nhân còn giải pháp 2 tốn `7` phép nhân
