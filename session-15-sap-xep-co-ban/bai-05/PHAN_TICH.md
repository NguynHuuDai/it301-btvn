# Phân tích lỗi: màn hình thứ tự giao

## 1. Chạy tay mã hiện tại

| Lượt | codes_out | minutes_out |
|---|---|---|
| Ban đầu | ['LZ501', 'LZ502', 'LZ503', 'LZ504', 'LZ505'] | [42, 18, 35, 12, 27] |
| 1 | ['LZ501', 'LZ502', 'LZ503', 'LZ504', 'LZ505'] | [12, 18, 35, 42, 27] |
| 2 | ['LZ501', 'LZ502', 'LZ503', 'LZ504', 'LZ505'] | [12, 18, 35, 42, 27] |
| 3 | ['LZ501', 'LZ502', 'LZ503', 'LZ504', 'LZ505'] | [12, 18, 27, 42, 35] |
| 4 | ['LZ501', 'LZ502', 'LZ503', 'LZ504', 'LZ505'] | [12, 18, 27, 35, 42] |

Sau khi xếp, mã LZ504 (12 phút) vẫn nằm ở vị trí cũ là chỉ số 3, trong khi thời gian 12 đã bị đổi chỗ lên vị trí 0 và ghép nhầm với mã LZ501.

## 2. Lỗi sửa dữ liệu gốc

Dòng làm list minutes gốc bị xếp lại là dòng minutes_out = minutes. Phép gán này không tạo list mới mà chỉ tạo thêm một tên biến cùng trỏ tới list minutes ban đầu, nên mọi thao tác đổi chỗ trên minutes_out đều sửa trực tiếp lên minutes.

List codes gốc không bị đổi vì đã dùng codes_out = codes.copy() để tạo bản sao độc lập (và trong mã hiện tại cũng chưa có thao tác đổi chỗ nào trên codes_out).

## 3. Lỗi mã không đi cùng thời gian

Dòng gây lỗi là dòng đổi chỗ ở cuối vòng lặp trong: minutes_out[i], minutes_out[min_index] = minutes_out[min_index], minutes_out[i]. Mã nguồn chỉ đổi chỗ phần tử trong minutes_out mà quên đổi chỗ hai phần tử ở cùng vị trí i và min_index trong codes_out.

Ở bước đổi chỗ (B4), cần thêm dòng: codes_out[i], codes_out[min_index] = codes_out[min_index], codes_out[i].

## 4. Lỗi khi không có đơn

Dòng làm chương trình dừng khi không có đơn là dòng truy cập chỉ số sorted_codes[0], sorted_minutes[0], sorted_codes[-1], sorted_minutes[-1] bên trong hàm summary.

Lỗi xảy ra ở hàm summary, không xảy ra ở hàm delivery_board (vì với list rỗng, n = 0, range(n - 1) là range(-1) nên vòng lặp không chạy và trả về hai list rỗng an toàn).

## 5. Danh sách lỗi và dữ liệu nhỏ nhất làm lộ lỗi

Có 3 lỗi tất cả:

| Lỗi | Dòng | Dữ liệu làm lộ |
|---|---|---|
| Không sao chép list minutes làm sửa đổi dữ liệu gốc | minutes_out = minutes | codes = ['A', 'B'], minutes = [2, 1] |
| Chỉ đổi chỗ minutes_out mà không đổi chỗ codes_out | minutes_out[i], minutes_out[min_index] = minutes_out[min_index], minutes_out[i] | codes = ['A', 'B'], minutes = [2, 1] |
| Không kiểm tra list rỗng trước khi truy cập phần tử đầu và cuối | sorted_codes[0], sorted_minutes[0], sorted_codes[-1], sorted_minutes[-1] | codes = [], minutes = [] |

## 6. Bộ nhớ phụ sau khi sửa

Sau khi sửa, delivery_board tạo hai list mới codes_out và minutes_out đều có độ dài n, nên bộ nhớ phụ cần dùng thêm là O(n).

Điều này chấp nhận được ở bài này vì yêu cầu nghiệp vụ bắt buộc không được làm thay đổi hai list gốc (do màn hình Đơn theo giờ nhận còn dùng tiếp dữ liệu đó).

## 7. Số phép so sánh và đổi chỗ với 2.000 đơn

Với n = 2.000 đơn:
Số phép so sánh là n(n - 1) / 2 = 2.000 x 1.999 / 2 = 1.999.000 phép so sánh.
Số lần đổi chỗ tối đa là n - 1 = 1.999 lần đổi chỗ (mỗi lần đổi ở cả hai list tính là một lần).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Rỗng: [], [] | delivery_board: ([], []); summary: Không có đơn | delivery_board: ([], []); summary: Không có đơn |
| Một đơn: ['LZ1'], [15] | delivery_board: (['LZ1'], [15]); summary: Gần nhất: LZ1 (15 phút) - Xa nhất: LZ1 (15 phút) | delivery_board: (['LZ1'], [15]); summary: Gần nhất: LZ1 (15 phút) - Xa nhất: LZ1 (15 phút) |
| Hai đơn cùng thời gian: ['LZ1', 'LZ2'], [20, 20] | delivery_board: (['LZ1', 'LZ2'], [20, 20]); summary: Gần nhất: LZ1 (20 phút) - Xa nhất: LZ2 (20 phút) | delivery_board: (['LZ1', 'LZ2'], [20, 20]); summary: Gần nhất: LZ1 (20 phút) - Xa nhất: LZ2 (20 phút) |
| Đơn gần nhất ở cuối: ['LZ1', 'LZ2', 'LZ3'], [30, 20, 10] | delivery_board: (['LZ3', 'LZ2', 'LZ1'], [10, 20, 30]); summary: Gần nhất: LZ3 (10 phút) - Xa nhất: LZ1 (30 phút) | delivery_board: (['LZ3', 'LZ2', 'LZ1'], [10, 20, 30]); summary: Gần nhất: LZ3 (10 phút) - Xa nhất: LZ1 (30 phút) |
| Đơn đã xếp sẵn: ['LZ1', 'LZ2', 'LZ3'], [10, 20, 30] | delivery_board: (['LZ1', 'LZ2', 'LZ3'], [10, 20, 30]); summary: Gần nhất: LZ1 (10 phút) - Xa nhất: LZ3 (30 phút) | delivery_board: (['LZ1', 'LZ2', 'LZ3'], [10, 20, 30]); summary: Gần nhất: LZ1 (10 phút) - Xa nhất: LZ3 (30 phút) |
