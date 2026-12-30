# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch | 1 (str), tiêu chí 1/2/3 (str) | stt. Mã / Giờ / Phòng / Phim / Ghế (giữ gốc) | Lỗi: Tiêu chí phải là 1, 2 hoặc 3 |
| 2. Đặt vé | 2 (str), mã suất (str), số vé (str->int) | Đã đặt vé suất <mã>, còn <n> ghế | Không có suất <mã>; Suất <mã> đã hết vé; Số vé phải từ 1 đến <ghế trống> |
| 3. Suất còn vé | 3 (str) | Suất có ghế > 0, xếp theo tiêu chí 1 | Không có lỗi |
| 4. Thoát | 4 (str) | Tạm biệt, dừng | Nhập sai menu 1-4 |

## 2. Luồng chương trình

1. shows = make_shows() (6 suất mẫu).
2. while True: in menu, đọc choice.
3. choice 1: nhập tiêu chí 1-3 -> sort_shows() trả list mới -> in; sai bắt ValueError.
4. choice 2: nhập mã, số vé -> đặt vé, trừ ghế -> in kết quả; sai bắt ValueError.
5. choice 3: lọc ghế > 0 -> xếp theo tiêu chí 1 -> in.
6. choice 4: chào và break.
7. Khác: báo nhập lại 1-4.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

Với s = [mã, phim, giờ, phòng, ghế]:
- TC1 (giờ tăng, phòng tăng): (s[2], s[3])
- TC2 (ghế giảm, giờ tăng, phòng tăng): (-s[4], s[2], s[3])
- TC3 (phim tăng, giờ tăng): (s[1], s[2])

So sánh tuple: so từ trái sang phải; bằng nhau mới xét phần tử tiếp. Đổi dấu -s[4] để ghế nhiều đứng trước.

Chạy tay TC2:
- S01: (-42, 19:30, P3)
- S02: (-120, 09:15, P1)
- S03: (-42, 09:15, P2)
- S04: (0, 21:50, P1)
- S05: (-80, 14:00, P2)
- S06: (-42, 19:30, P1)

Thứ tự đúng: S02 (120) -> S05 (80) -> S03 (42, 09:15, P2) -> S06 (42, 19:30, P1) -> S01 (42, 19:30, P3) -> S04 (0).

## 4. Vì sao reverse=True sai

reverse=True đảo ngược cả tuple (ghế, giờ, phòng) nên giờ và phòng bị xếp giảm dần. Nhóm 42 ghế sẽ ra sai: S01 (19:30, P3) -> S06 (19:30, P1) -> S03 (09:15, P2) thay vì S03 -> S06 -> S01.

## 5. Big-O, sorted và list.sort()

- sort_shows dùng sorted() (Timsort): thời gian O(n log n), bộ nhớ phụ O(n). 20.000 suất chạy < 2 giây.
- sorted(): trả list mới, giữ nguyên gốc.
- list.sort(): sửa trực tiếp list gốc, trả None.
