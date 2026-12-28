# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng     | Dữ liệu nhập (kiểu)      | Kết quả in ra khi hợp lệ                                 | Thông báo trong các bẫy                                |
| ------------- | ------------------------ | -------------------------------------------------------- | ------------------------------------------------------ |
| 1. Xem thứ tự | Không nhập thêm          | In từng khách theo thứ tự, hoặc `Không còn khách chờ`    | Không có lỗi dữ liệu                                   |
| 2. Check-in   | Mã vé, nhóm, ghế (chuỗi) | `Đã check-in <mã>` và thêm khách vào danh sách           | Mã vé sai; trùng mã vé; nhóm sai; ghế sai; trùng ghế   |
| 3. Mời khách  | Số khách `k` (chuỗi)     | `Mời lên máy bay: <mã>, ...` và xóa khách khỏi danh sách | `k` không phải số, nhỏ hơn 1 hoặc lớn hơn số khách chờ |
| 4. Thoát      | Không nhập thêm          | `Còn <n> khách chờ. Tạm biệt!` rồi dừng                  | Không có                                               |
| Menu chính    | Chọn 1-4 (chuỗi)         | Chạy chức năng tương ứng                                 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`  |

## 2. Luồng chương trình

1. Tạo danh sách mẫu bằng `make_passengers()`.
2. In menu và đọc lựa chọn.
3. Nếu là `1`, tạo bản chép đã xếp bằng `boarding_order()` rồi in từng khách.
4. Nếu là `2`, đọc mã vé, nhóm, ghế; gọi `check_in()`; bắt `ValueError` và in `Lỗi: <thông báo>`.
5. Nếu là `3`, đọc `k`; gọi `board()`; bắt `ValueError` và in `Lỗi: <thông báo>`.
6. Nếu là `4`, in số khách còn lại và kết thúc.
7. Với lựa chọn khác, in thông báo menu sai.
8. Sau chức năng 1-3 hoặc lỗi, quay lại bước 2.

### Trường hợp bẫy

- Mã vé `vj1007` được chuẩn hóa thành `VJ1007`; nhóm `thường` và ghế `25d` được chuẩn hóa thành `Thường` và `25D`.
- Mã vé trùng được kiểm tra trước khi thêm; ghế trùng được kiểm tra sau khi chuẩn hóa.
- Mã vé sai, nhóm sai hoặc ghế sai đều được bắt ở menu và không làm dừng chương trình.
- `k` bằng `0`, không phải số hoặc lớn hơn số khách chờ đều báo lỗi; mời hết khách thì danh sách trống.
- Xem thứ tự chỉ dùng bản chép, nên danh sách check-in không đổi.

## 3. Khóa so sánh ba tiêu chí

Hai khách được so sánh bằng bộ khóa `(rank, -row, letter)`:

- `rank`: `Hỗ trợ đặc biệt` = 0, `SkyBoss` = 1, `Thường` = 2; rank nhỏ hơn đứng trước.
- `row`: hàng ghế thực tế, nhưng lấy `-row` để hàng lớn đứng trước khi so sánh tăng dần.
- `letter`: chữ ghế `A` đến `F`, dùng trực tiếp để chữ nhỏ đứng trước.

Ví dụ `31A` có khóa `(2, -31, "A")`, `31F` có `(2, -31, "F")`; `31A` đứng trước. Khóa này làm cả ba tiêu chí tăng dần theo quy tắc của Insertion sort, riêng hàng được đảo dấu.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### Giải thuật từng bước

1. Tạo bản chép `ordered` của danh sách; không sửa danh sách gốc.
2. Với `index` từ 1 đến cuối, lấy `current` và khóa của nó.
3. Dịch `ordered[position - 1]` sang phải khi khóa của nó lớn hơn khóa `current`.
4. Chèn `current` vào vị trí trống.
5. Lặp lại cho khách kế tiếp.

### Lưu đồ

```text
[Bắt đầu]
   |
   v
Tạo bản chép ordered
   |
   v
index = 1
   |
   v
index <= cuối? --Không--> [Kết thúc]
   | Có
   v
current = ordered[index], position = index
   |
   v
position > 0 và khóa(current) < khóa(ordered[position-1])?
   | Có                         | Không
   v                            v
Dịch phần tử sang phải         Chèn current tại position
position--                        |
   |                              |
   +------------------------------+
   |
   v
index++
   |
   +----> (quay lại kiểm tra index)
```

### Chạy tay 6 khách mẫu

Danh sách đầu: `VJ1001` (Thường, 12C), `VJ1002` (SkyBoss, 2A), `VJ1003` (Thường, 31F), `VJ1004` (Hỗ trợ đặc biệt, 18B), `VJ1005` (Thường, 31A), `VJ1006` (SkyBoss, 1C).

| Bước | Khách chèn | Danh sách sau khi chèn             |
| ---- | ---------- | ---------------------------------- |
| 0    | -          | 1001, 1002, 1003, 1004, 1005, 1006 |
| 1    | 1002       | 1002, 1001, 1003, 1004, 1005, 1006 |
| 2    | 1003       | 1002, 1003, 1001, 1004, 1005, 1006 |
| 3    | 1004       | 1004, 1002, 1003, 1001, 1005, 1006 |
| 4    | 1005       | 1004, 1002, 1005, 1003, 1001, 1006 |
| 5    | 1006       | 1004, 1002, 1006, 1005, 1003, 1001 |

Kết quả cuối: `VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001`.
