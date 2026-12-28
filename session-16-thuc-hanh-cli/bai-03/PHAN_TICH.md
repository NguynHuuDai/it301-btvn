# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | Menu chính: "1" (str); Menu phụ: "1" hoặc "2" (str) | Danh sách "Mã | Giờ | Tên phim | X ghế trống" (0 ghế in "Hết vé") và "(xếp xong sau <k> lượt)" | Menu phụ sai: Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2. |
| 2. Thêm suất chiếu | Mã (str), tên phim (str), giờ HH:MM (str), số ghế (int) | Đã thêm suất <MÃ> | Lỗi: Mã suất trống hoặc đã có: <mã>; Tên phim không được để trống; Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59; Số ghế phải là số nguyên từ 0 đến 200 |
| 3. Đặt vé | Mã (str), số vé (int) | Đã đặt <n> vé suất <MÃ> (còn <k> ghế) | Lỗi: Không có suất <mã>; Số vé phải từ 1 đến 10; Suất <mã> chỉ còn <k> ghế |
| 4. Thoát | Menu chính: "4" (str) | In "Tạm biệt!" và thoát | Menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 4. |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo shows = make_shows().
2. Vòng lặp while True:
   - In menu chính (show_menu()) và đọc choice.
   - 1: In menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống), đọc sub_choice -> gọi sort_shows(shows, 1) hoặc sort_shows(shows, 2) rồi in kết quả; sai thì báo lỗi menu phụ.
   - 2: Nhập mã, tên, giờ, ghế -> gọi add_show(...); bắt ValueError in Lỗi: <thông báo>.
   - 3: Nhập mã, số vé -> gọi book(...); bắt ValueError in Lỗi: <thông báo>.
   - 4: In "Tạm biệt!" và break.
   - Khác: Báo nhập lại từ 1 đến 4.

## 3. Hàm so sánh cho hai cách xếp

Hàm _comes_before(a, b, mode) trả về True nếu a đứng trước b:
- mode == 1 (theo giờ tăng dần): khác giờ thì a[2] < b[2]; cùng giờ thì a[0].upper() < b[0].upper().
- mode == 2 (theo ghế giảm dần): khác ghế thì a[3] > b[3]; cùng ghế thì a[0].upper() < b[0].upper().

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

- Giải thuật: Sao chép shows sang result. Lặp i từ 0 đến n-2: đặt swapped = False, passes += 1. Lặp j từ 0 đến n-2-i: nếu result[j+1] đứng trước result[j] thì đổi chỗ và đặt swapped = True. Cuối lượt nếu not swapped thì break. Trả về (result, passes).
- Lưu đồ: Bắt đầu -> Sao chép -> i < n-1 (Sai -> Trả về) -> swapped = False, passes += 1 -> j < n-1-i (Đúng -> So sánh, sai thứ tự thì đổi chỗ & swapped = True, j += 1) -> swapped == False? (Đúng -> Trả về; Sai -> i += 1).
- Chạy tay xếp theo giờ (mode = 1):
  - Ban đầu: [S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)]
  - Lượt 1: [S2(09:15), S3(14:00), S4(10:45), S1(19:30), S5(21:50)] (swapped = True)
  - Lượt 2: [S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)] (swapped = True)
  - Lượt 3: [S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)] (swapped = False -> dừng)
  - Lý do lượt 3 vẫn chạy: Cuối lượt 2 vẫn có đổi chỗ nên thuật toán chưa biết list đã xếp xong; phải chạy thêm lượt 3 để kiểm tra thấy swapped = False mới dừng sớm.
