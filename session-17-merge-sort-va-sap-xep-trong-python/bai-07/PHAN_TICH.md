# Phân tích lỗi: ô "Chuyến rẻ nhất"

## 1. Cây chia và các lần trộn của mã hiện tại

Ban đầu: [FT101(250), FT108(290), FT102(310), FT103(250), FT110(275), FT105(290)]

Cây chia:
- Nhánh trái: [FT101(250), FT108(290), FT102(310)] -> [FT101(250)] và [FT108(290), FT102(310)] -> [FT108(290)] và [FT102(310)]
- Nhánh phải: [FT103(250), FT110(275), FT105(290)] -> [FT103(250)] và [FT110(275), FT105(290)] -> [FT110(275)] và [FT105(290)]

Các lần trộn (mã hiện tại dùng dấu <):
- Trộn 1: [FT108(290)] + [FT102(310)] -> [FT108(290), FT102(310)]
- Trộn 2: [FT101(250)] + [FT108(290), FT102(310)] -> [FT101(250), FT108(290), FT102(310)]
- Trộn 3: [FT110(275)] + [FT105(290)] -> [FT110(275), FT105(290)]
- Trộn 4: [FT103(250)] + [FT110(275), FT105(290)] -> [FT103(250), FT110(275), FT105(290)]
- Trộn 5: [FT101(250), FT108(290), FT102(310)] + [FT103(250), FT110(275), FT105(290)] -> [FT103(250), FT101(250), FT110(275), FT105(290), FT108(290), FT102(310)]

## 2. Lần trộn đưa FT103 lên trước

- Xảy ra ở lần trộn 5 (trộn cuối cùng giữa nhánh trái và nhánh phải).
- Phép so sánh quyết định: if key(left[i]) < key(right[j]) khi left[0] = FT101(250) và right[0] = FT103(250). Vì 250 < 250 là False nên rơi vào nhánh else, lấy FT103 ở bên phải trước FT101 ở bên trái (tương tự FT105 bị đưa lên trước FT108).

## 3. Tính ổn định và dấu so sánh

- Tính ổn định: Giữ nguyên thứ tự ban đầu của các phần tử có khóa bằng nhau sau khi sắp xếp.
- Cần ở bước so sánh trong vòng trộn (while): vì nhánh trái chứa các phần tử đứng trước trong danh sách gốc, khi khóa bằng nhau phải ưu tiên lấy bên trái. Dùng dấu < làm lấy bên phải trước khi bằng nhau, gây mất tính ổn định. Đổi thành <= để sửa.

## 4. Vì sao lỗi không lộ khi giá khác nhau

- Khi mọi chuyến khác giá nhau, không bao giờ xảy ra trường hợp key(left[i]) == key(right[j]), nên dấu < và <= cho cùng một kết quả.

## 5. Lát cắt với k âm và cách sửa

- Với k = -1, ranked[:-1] lấy toàn bộ phần tử trừ phần tử cuối cùng (trả về 5 chuyến thay vì rỗng).
- Với k = 0, ranked[:0] trả về list rỗng [].
- Cách sửa: Thêm if k <= 0: return [] ngay đầu hàm cheapest trước khi sắp xếp.

## 6. Dùng sorted thay thế

- Có giữ đúng quy định. Hàm sorted() của Python dùng thuật toán Timsort ổn định, nên các chuyến cùng giá vẫn giữ nguyên thứ tự giờ khởi hành ban đầu.

## 7. Độ phức tạp và ý tưởng khi k nhỏ

- Thời gian: O(n log n) do Merge sort sắp xếp toàn bộ n chuyến.
- Bộ nhớ phụ: O(n) do tạo các mảng con khi chia/trộn và mảng ranked.
- Ý tưởng khi k rất nhỏ và n lớn: Duyệt một lần kết hợp cấu trúc dữ liệu giữ đúng k phần tử nhỏ nhất (như max-heap kích thước k) để giảm thời gian xuống O(n log k), không cần sắp xếp cả n chuyến.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| 6 chuyến mẫu, k = 0 | [] | [] |
| 6 chuyến mẫu, k = 10 | 6 chuyến | 6 chuyến |
| List rỗng [], k = 3 | [] | [] |
| Ba chuyến cùng giá 200: (06:00,200,A), (08:00,200,B), (10:00,200,C), k = 3 | [A, B, C] | [A, B, C] |
