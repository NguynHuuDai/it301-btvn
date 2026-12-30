# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các bưu cục | 1 (str) | stt. Tên bưu cục: n bưu phẩm | Không có lỗi |
| 2. Nhận bưu phẩm | 2 (str), số bưu cục (str->int), mã VPxxxx (str), giờ HH:MM (str) | Đã nhận <mã> tại bưu cục <tên> | Bưu cục phải từ 1 đến <k>; Mã bưu phẩm phải có dạng VP và 4 chữ số; Mã bưu phẩm đã có: <mã>; Giờ phải có dạng HH:MM từ 06:00 đến 21:00; Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>) |
| 3. Xem bảng kê chung | 3 (str) | Danh sách bưu phẩm xếp theo giờ và dòng Tổng <n> bưu phẩm, <c> phép so sánh (không sửa gốc) | Rỗng thì 0 bưu phẩm, 0 phép so sánh; 1 bưu cục trả list mới |
| 4. Xem trong khung giờ | 4 (str), giờ bắt đầu (str), giờ kết thúc (str) | Các bưu phẩm có start <= giờ <= end; rỗng in Không có bưu phẩm trong khung giờ này | Giờ phải có dạng HH:MM từ 06:00 đến 21:00; Giờ bắt đầu không được muộn hơn giờ kết thúc |
| 5. Thoát | 5 (str) | Tạm biệt và dừng | Lựa chọn ngoài 1-5: báo nhập lại |

## 2. Luồng chương trình

1. Khởi tạo offices = make_offices() (3 bưu cục mẫu).
2. Vòng lặp while True: in menu chính, đọc choice.
3. choice 1: duyệt offices in stt, tên và số lượng bưu phẩm.
4. choice 2: nhập bưu cục, mã, giờ -> gọi hàm nhận (kiểm tra theo đúng thứ tự: bưu cục -> mã -> trùng mã -> giờ -> giờ >= giờ cuối); bắt ValueError in Lỗi: <thông báo>.
5. choice 3: gọi merge_all(offices) -> in bảng kê chung và dòng tổng n bưu phẩm, c phép so sánh.
6. choice 4: nhập giờ bắt đầu, kết thúc -> lọc trong khung giờ [start, end]; sai bắt ValueError in Lỗi: <thông báo>.
7. choice 5: chào và break.
8. Khác: báo nhập lại 1-5.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

Giải thuật merge_all(offices):
1. Khởi tạo result = [], total_cmp = 0.
2. Duyệt lần lượt từng danh sách items của mỗi bưu cục trong offices:
   - Nếu result đang rỗng: gán result = items[:] (bản sao mới, 0 phép so sánh).
   - Ngược lại: gọi result, cmp = merge_two(result, items), cộng dồn total_cmp += cmp.
3. Trả về (result, total_cmp).

Lưu đồ:
Bắt đầu -> result = [], total_cmp = 0 -> Duyệt từng bưu cục
-> [Còn bưu cục?] --Sai--> Trả (result, total_cmp)
                  --Đúng--> [result rỗng?] --Đúng--> result = items[:]
                                           --Sai---> result, c = merge_two(result, items); total_cmp += c
                  (quay lại kiểm tra bưu cục tiếp theo)

Chạy tay trên dữ liệu mẫu (số phép so sánh cộng dồn: 0, 4, 11):
- Sau bưu cục 1 (Cầu Giấy, 3 bưu phẩm): result có 3 phần tử (sao chép mới), số phép so sánh = 0.
- Sau bưu cục 2 (Hà Đông, 2 bưu phẩm): trộn 3 phần tử với 2 phần tử, tốn thêm 4 phép so sánh -> tổng cộng 0 + 4 = 4 phép so sánh (VP1001 của Cầu Giấy đứng trước VP1002 của Hà Đông khi cùng 07:10).
- Sau bưu cục 3 (Long Biên, 3 bưu phẩm): trộn 5 phần tử với 3 phần tử, tốn thêm 7 phép so sánh -> tổng cộng 4 + 7 = 11 phép so sánh.

## 4. Quy định cùng giờ

- Trong merge_two(left, right), điều kiện so sánh là left[i][0] <= right[j][0] (dùng <= thay vì <). Khi hai bưu phẩm cùng giờ, thuật toán luôn ưu tiên lấy bên left trước.
- Vì merge_all trộn lần lượt từng bưu cục vào result (các bưu cục trước luôn nằm ở nhánh left, bưu cục mới luôn nằm ở nhánh right), nên hai bưu phẩm cùng giờ luôn giữ nguyên thứ tự: bưu cục đứng trước trong danh sách sẽ đi trước (ví dụ VP1001 ở Cầu Giấy trước VP1002 ở Hà Đông).

## 5. Chi phí khi có k bưu cục

- Với k bưu cục, mỗi bưu cục m bưu phẩm, trộn lần lượt từ trái sang phải có số phần tử phải chép qua từng lượt là: 2m + 3m + ... + km ≈ k^2 * m / 2.
- Gợi ý cách trộn tốn ít hơn: trộn theo cặp kiểu cây nhị phân (divide and conquer / pairwise merge), gộp từng cặp danh sách lại rồi lặp tiếp đến khi còn 1 danh sách. Hoặc dùng Min-Heap kích thước k (k-way merge) để giảm chi phí xuống O(k * m * log k).
