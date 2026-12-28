# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | Menu chính: 1 (str) | stt. Mã vé | Nhóm | ghế Ghế (không sửa danh sách gốc; rỗng in Không còn khách chờ) | Không có lỗi nhập liệu |
| 2. Check-in hành khách | Mã vé (str), nhóm (str), ghế (str) | Đã check-in <MÃ> | Lỗi: Mã vé phải có dạng VJ và 4 chữ số; Hành khách đã check-in: <mã>; Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường; Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F; Ghế <ghế> đã có người |
| 3. Mời khách lên máy bay | Số khách k (int) | Mời lên máy bay: <mã>, <mã> (xóa khỏi danh sách chờ) | Lỗi: Số khách phải từ 1 đến <n>; Không còn khách chờ |
| 4. Thoát | Menu chính: 4 (str) | Tạm biệt! và thoát | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình

1. Khởi tạo passengers = make_passengers() (6 khách mẫu).
2. Vòng lặp while True:
   - In menu chính (show_menu()) và đọc choice.
   - 1: Gọi sort_passengers(passengers) trên bản sao -> rỗng in Không còn khách chờ, có khách in theo số thứ tự.
   - 2: Nhập mã vé, nhóm, ghế -> gọi check_in(...); bắt ValueError in Lỗi: <thông báo>.
   - 3: Nhập số khách -> gọi call_boarding(...); bắt ValueError in Lỗi: <thông báo>.
   - 4: In Tạm biệt! và break.
   - Khác: Báo nhập số từ 1 đến 4.

## 3. Khóa so sánh ba tiêu chí

Hàm boarding_key(passenger) trả về tuple (hang_nhom, -so_hang, chu_ghe):
- hang_nhom (tăng dần): Hỗ trợ đặc biệt = 0, SkyBoss = 1, Thường = 2.
- -so_hang (giảm dần): thêm dấu âm để hàng lớn đứng trước hàng nhỏ (ví dụ -31 < -12 nên hàng 31 trước hàng 12).
- chu_ghe (tăng dần): A < B < C < D < E < F (ví dụ 31A trước 31F).

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

- Giải thuật: Sao chép passengers sang result. Lặp i từ 1 đến n-1: gán current = result[i], current_key = boarding_key(current), j = i - 1. Trong khi j >= 0 và boarding_key(result[j]) > current_key thì dịch result[j+1] = result[j] và giảm j. Cuối cùng gán result[j+1] = current. Trả về result.
- Lưu đồ: Bắt đầu -> Sao chép -> i = 1 -> i < n? (Sai -> Trả về result) -> current = result[i], j = i - 1 -> j >= 0 và key(result[j]) > key(current)? (Đúng -> result[j+1] = result[j], j -= 1) -> result[j+1] = current, i += 1.
- Chạy tay trên 6 khách mẫu (HT: Hỗ trợ đặc biệt, SB: SkyBoss, Th: Thường):
  - Ban đầu: [VJ1001(Th,12C), VJ1002(SB,2A), VJ1003(Th,31F), VJ1004(HT,18B), VJ1005(Th,31A), VJ1006(SB,1C)]
  - i = 1 (VJ1002): [VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006]
  - i = 2 (VJ1003): [VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006]
  - i = 3 (VJ1004): [VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006]
  - i = 4 (VJ1005): [VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006]
  - i = 5 (VJ1006): [VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]
  - Kết quả: VJ1004(18B), VJ1002(2A), VJ1006(1C), VJ1005(31A), VJ1003(31F), VJ1001(12C).
