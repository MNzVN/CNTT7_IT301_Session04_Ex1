# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem lịch sử và điểm** (`show_history`) | Không cần nhập thêm; đọc `bills` (`list[int]`). | In từng hóa đơn theo dạng `<stt>. <số_tiền>đ`, cuối danh sách in `Điểm: <p> - Hạng: <hạng>`. | **Lịch sử rỗng (`[]`):** in `Chưa có hóa đơn nào.` (không lỗi). |
| **2. Thêm hóa đơn** (`add_bill` / `add_menu`) | `amount_text` (`str`) từ `input()`. | Thêm `amount` (`int`) vào cuối `bills`, in `Đã thêm hóa đơn <số_tiền>đ. Điểm mới: <p>.`. | **Ngoài khoảng `[1.000, 5.000.000]`, số thực (`12.5`), chữ (`abc`), rỗng/dấu cách:** ném `ValueError` và in `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; giữ nguyên `bills`. |
| **3. Đếm hóa đơn lớn** (`count_big` / `count_menu`) | `threshold` (`str` $\rightarrow$ `int > 0`) từ `input()`. | In `Có <k> hóa đơn từ <ngưỡng>đ trở lên.` (tính cả hóa đơn có giá trị bằng ngưỡng `>=`). | **Ngưỡng là chữ (`abc`), rỗng, số thực hoặc $\le 0$:** in `Lỗi: Ngưỡng phải là số nguyên dương`.<br>**Lịch sử rỗng hoặc ngưỡng lớn hơn mọi hóa đơn:** in `Có 0 hóa đơn...`. |
| **4. Hóa đơn lớn nhất** (`largest` / `largest_menu`) | Không cần nhập thêm; đọc `bills` (`list[int]`). | In `Hóa đơn lớn nhất: <số_tiền>đ`. | **Lịch sử rỗng (`[]`):** `largest` trả `None`, CLI in `Chưa có hóa đơn nào.`.<br>**Nhiều hóa đơn bằng nhau đạt max:** trả đúng giá trị lớn nhất đó. |
| **5. Thoát & chọn menu** (`main`) | `choice` (`str`) từ `input()`. | Nhập `"5"`: in `Cảm ơn quý khách. Hẹn gặp lại!` và thoát vòng lặp. | **Nhập khác `"1"`..`"5"` (ví dụ `"x"`, `"0"`, rỗng):** in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại. |

## 2. Luồng chương trình

1. Khởi tạo danh sách hóa đơn mẫu `bills = make_bills()` (sao chép độc lập từ `SAMPLE_BILLS`).
2. Vào vòng lặp vô hạn `while True`:
   * Gọi `show_menu()` hiển thị 5 lựa chọn nghiệp vụ.
   * Đọc chuỗi `choice = input(...).strip()`.
   * Điều hướng theo `choice`:
     * `"1"` $\rightarrow$ `show_history(bills)`: duyệt in danh sách, tính `total_points(bills)` và suy ra hạng thẻ qua `tier(points)`.
     * `"2"` $\rightarrow$ `add_menu(bills)`: gọi `add_bill(bills, raw)` kiểm tra tính hợp lệ; bắt `ValueError` nếu dữ liệu sai, ngược lại cập nhật `bills` và in điểm mới.
     * `"3"` $\rightarrow$ `count_menu(bills)`: kiểm tra ngưỡng nguyên dương, gọi `count_big(bills, threshold)` và in số hóa đơn thỏa điều kiện.
     * `"4"` $\rightarrow$ `largest_menu(bills)`: gọi `largest(bills)` và in giá trị lớn nhất (hoặc báo rỗng).
     * `"5"` $\rightarrow$ in lời chào tạm biệt và `break` kết thúc chương trình.
     * Giá trị khác $\rightarrow$ in thông báo lựa chọn không hợp lệ và quay lại đầu vòng lặp.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `total_points` | `index >= len(bills)`: đã duyệt hết danh sách (hoặc `bills` rỗng) $\rightarrow$ trả về `0`. | `(bills[index] // 10000) + total_points(bills, index + 1)` | Mỗi lần gọi tăng `index` lên `1`, khoảng cách `len(bills) - index` giảm `1` sau mỗi bước và chắc chắn chạm `index >= len(bills)` sau đúng `n` bước. |
| `count_big` | `index >= len(bills)`: đã duyệt hết danh sách (hoặc `bills` rỗng) $\rightarrow$ trả về `0`. | `(1 if bills[index] >= threshold else 0) + count_big(bills, threshold, index + 1)` | Tham số `index` tăng thêm `1` ở mỗi lời gọi đệ quy, hội tụ về mốc dừng `index >= len(bills)` sau đúng `n` bước. |
| `largest` | - `index >= len(bills)`: trả về `None`.<br>- `index == len(bills) - 1`: chỉ còn 1 phần tử cuối cùng $\rightarrow$ trả về `bills[index]`. | So sánh `bills[index]` với `rest_max = largest(bills, index + 1)`, trả về giá trị lớn hơn (không dùng `max()`). | Mỗi lời gọi tăng `index` thêm `1`, tiến thẳng tới phần tử cuối `index == len(bills) - 1` sau `n - 1` bước. |

**Chuỗi lời gọi của `total_points([45000, 120000, 59000])`:**
* **Chiều gọi xuống:**
  1. `total_points(bills, index=0)` $\rightarrow$ `(45000 // 10000) + total_points(bills, index=1)` $= 4 + \dots$
  2. `total_points(bills, index=1)` $\rightarrow$ `(120000 // 10000) + total_points(bills, index=2)` $= 12 + \dots$
  3. `total_points(bills, index=2)` $\rightarrow$ `(59000 // 10000) + total_points(bills, index=3)` $= 5 + \dots$
  4. `total_points(bills, index=3)` $\rightarrow$ chạm cơ sở `3 >= 3`, **trả về `0`**.
* **Chiều quay lên:**
  1. Khung `index=2`: `5 + 0 = 5` $\rightarrow$ trả về `5`.
  2. Khung `index=1`: `12 + 5 = 17` $\rightarrow$ trả về `17`.
  3. Khung `index=0`: `4 + 17 = 21` $\rightarrow$ trả về **`21`**.

## 4. Hội viên có 5.000 hóa đơn

* **Vấn đề xảy ra:** Cả ba hàm `total_points`, `count_big` và `largest` đều đệ quy tuyến tính theo từng hóa đơn, nên với `5.000` hóa đơn, độ sâu call stack đạt **`5.000` – `5.001` khung** đồng thời ($O(n)$ bộ nhớ phụ). Mức này vượt quá giới hạn độ sâu đệ quy mặc định của CPython (`sys.getrecursionlimit() == 1000`), khiến chương trình dừng đột ngột và ném lỗi **`RecursionError: maximum recursion depth exceeded`**.
* **Hướng xử lý:** Trong thực tế sản phẩm với lịch sử giao dịch dài (hàng nghìn hóa đơn), cần chuyển các hàm tổng hợp (`total_points`, `count_big`, `largest`) sang **vòng lặp `for`** (hoặc hàm tích hợp dùng vòng lặp bên trong như `sum(...)`) để duyệt tuần tự với thời gian $O(n)$ và bộ nhớ phụ **$O(1)$**, loại bỏ hoàn toàn nguy cơ tràn call stack.