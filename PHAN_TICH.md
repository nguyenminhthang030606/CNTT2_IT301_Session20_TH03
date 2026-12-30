# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Xử lý lỗi / Bẫy |
|---|---|---|---|
| **1. Xem danh mục** | Chọn `1` | In danh sách và `Có <n> sản phẩm` | Kho rỗng: in `Có 0 sản phẩm` |
| **2. Lọc theo giá** | Chọn `1`–`4`, mức giá | In các sản phẩm thỏa điều kiện và `Có <n> sản phẩm` | - Chọn sai: `Lỗi: Lựa chọn lọc phải từ 1 đến 4`<br>- Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`<br>- `low > high`: `Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>`<br>- Không có sản phẩm: `Có 0 sản phẩm` |
| **3. Gợi ý theo ngân sách** | Ngân sách (`0`..`200000000`) | In `Vừa túi tiền nhất: ...` và `Rẻ nhất vượt ngân sách: ...` | Ngân sách quá nhỏ/quá lớn hoặc kho rỗng thì dòng không có in `không có` |
| **4. Thêm sản phẩm** | Giá, mã (`NK` + 4 số), tên (1–40 ký tự) | `Đã thêm <mã> ở vị trí <i>` (tính từ 1) | Sai giá/mã/tên hoặc trùng mã thì báo `Lỗi: ...` và không thêm |
| **5. Thoát** | Chọn `5` | Báo số sản phẩm và tạm biệt | Dừng vòng lặp |

## 2. Luồng chương trình và menu phụ

1. Khởi tạo `catalog = make_catalog()` và `codes` (tập các mã đang có).
2. Lặp `while True`, in menu chính và đọc lựa chọn:
   - `1`: Gọi `show_rows(catalog)`.
   - `2`: Mở menu phụ (`1` trong khoảng, `2` dưới mức giá, `3` từ mức giá trở lên, `4` quay lại), gọi hàm lọc tương ứng và in kết quả.
   - `3`: Nhập ngân sách, gọi `suggest()` và in 2 dòng gợi ý.
   - `4`: Nhập giá, mã, tên, gọi `add_product()` để chèn đúng chỗ theo `(giá, mã)`.
   - `5`: Thoát chương trình.
3. Mọi lỗi `ValueError` đều được bắt và in `Lỗi: <thông báo>`, chương trình không bị dừng.

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

- **Mốc tìm `bisect_left`:**
  - `in_range(low, high)`: `left = bisect_left(catalog, (low,))`, `right = bisect_left(catalog, (high + 1,))` -> `catalog[left:right]`
  - `below(price)`: `right = bisect_left(catalog, (price,))` -> `catalog[:right]`
  - `at_least(price)`: `left = bisect_left(catalog, (price,))` -> `catalog[left:]`
  - `suggest(budget)`: `idx = bisect_left(catalog, (budget + 1,))` -> lấy `catalog[idx - 1]` và `catalog[idx]` (nếu hợp lệ).
- **Vì sao `(giá,)` đứng trước mọi sản phẩm cùng giá?**
  Trong Python, tuple ngắn hơn sẽ nhỏ hơn tuple dài hơn nếu phần tử đầu bằng nhau, ví dụ `(3990000,) < (3990000, "NK1002", "...")`. Nhờ đó `bisect_left` luôn tìm đúng vị trí đầu tiên của nhóm cùng giá.

| Mốc tìm | Vị trí `bisect_left` |
|---|---|
| `3.990.000` | `1` |
| `4.000.000` | `3` |
| `8.990.000` | `4` |
| `9.000.000` | `6` |

## 4. Mốc "giá đến + 1"

- Dùng `bisect_left(catalog, (high + 1,))` để tìm vị trí đầu tiên có giá **lớn hơn hẳn `high`**, nhờ đó lát cắt `catalog[left:right]` lấy được cả các sản phẩm có giá đúng bằng `high`.
- Nếu dùng `bisect_right(catalog, (high,))` sẽ sai vì `(high,)` vẫn nhỏ hơn mọi tuple `(high, mã, tên)`, nên nó dừng ngay trước nhóm cùng giá và làm mất các sản phẩm bằng `high`.

## 5. Big-O

- **Lọc (`in_range`, `below`, `at_least`):** $O(\log n + k)$ (với $k$ là số sản phẩm trả về).
- **Gợi ý (`suggest`):** $O(\log n)$.
- **Thêm sản phẩm (`add_product`):** $O(n)$ (tìm vị trí $O(\log n)$, kiểm tra trùng mã $O(1)$, chèn vào list $O(n)$).