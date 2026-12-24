# Phân tích và thiết kế: bán hàng Phúc Long

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thực đơn | str | Danh sách món: mã, tên, giá | Không có |
| 2. Bán món | str (mã món), str đổi sang int (số ly 1-20) | Đã bán <tên>. Trong ca: <tổng ly> ly | Lỗi: Không có món <MÃ> / Lỗi: Số ly phải từ 1 đến 20 |
| 3. Thống kê ca | str | Từng món đã bán theo thứ tự thực đơn và Tổng doanh thu | Ca rỗng: Tổng doanh thu: 0đ |
| 4. Món bán chạy nhất | str | Món nhiều ly nhất (trùng thì in hết theo thứ tự thực đơn) | Lỗi: Ca này chưa bán món nào |
| 5. Thoát | str | Thoát chương trình | Không có |
| Menu sai | str | Không có | Báo chọn lại, không dừng chương trình |

## 2. Luồng chương trình

1. Khởi tạo `menu = make_menu()`, `sales = {}`.
2. Lặp vô hạn: in menu, đọc lựa chọn.
3. `1`: duyệt `menu`, in từng món.
4. `2`: chuẩn hóa mã `strip().upper()`. Sai mã -> báo lỗi. Ép kiểu `int` số ly, ngoài `[1, 20]` -> báo lỗi. Hợp lệ -> `sales[ma] = sales.get(ma, 0) + qty`, in kết quả.
5. `3`: duyệt `menu`, in món có trong `sales`, tính và in tổng doanh thu.
6. `4`: `sales` rỗng -> báo lỗi. Ngược lại tìm `max_ly`, duyệt `menu` in tất cả món đạt `max_ly`.
7. `5`: thoát vòng lặp.
8. Khác: báo lỗi và lặp lại.

## 3. Dict sales sau từng lần bán

| Lần bán | sales sau lần bán |
|---|---|
| Ban đầu | {} |
| Chọn 4 (ca rỗng) | {} |
| Bán td02, 3 ly | {'TD02': 3} |
| Bán XX99, 1 ly | {'TD02': 3} |

## 4. So sánh list các lần bán và dict đếm

Gọi n là số lần bán (100.000), m là số món (5):

- List các lần bán (cách cũ):
  - Ghi 1 lần bán: O(1), dễ sai do trùng mã khác chữ hoa/thường.
  - Thống kê cả ca: O(n * m) hoặc O(n^2) do vòng lặp lồng nhau, chậm khi ca đông.
- Dict đếm (cách mới):
  - Ghi 1 lần bán: O(1) trung bình, chuẩn hóa mã ngay từ đầu.
  - Thống kê cả ca: O(m), không phụ thuộc n, chạy 100.000 lần dưới 2 giây.
