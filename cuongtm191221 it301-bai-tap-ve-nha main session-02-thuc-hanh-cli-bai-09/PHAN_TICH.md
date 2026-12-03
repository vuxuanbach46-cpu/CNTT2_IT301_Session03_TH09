# Phân tích và thiết kế: báo cáo cuối ca The Coffee House

## 1. Input / Output

| Chức năng          | Dữ liệu nhập (kiểu)                 | Kết quả in ra khi hợp lệ                                        | Thông báo trong các bẫy                                                     |
| ------------------ | ----------------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------------------- |
| 1. Ghi đơn mới     | Số thứ tự món (str), số ly (str)    | Thêm đơn mới, tự sinh mã đơn tiếp theo                          | Món phải là số từ 1 đến 5; Số ly phải là số nguyên từ 1 đến 20              |
| 2. Báo cáo cuối ca | Danh sách đơn (list), top = 3 (int) | Tổng số ly, số món khác nhau, món bán chạy nhất, 3 đơn gần nhất | Sổ rỗng: Ca này chưa có đơn nào. Nếu bằng số ly thì lấy món xuất hiện trước |
| 3. Tra cứu đơn     | Mã đơn (str)                        | In mã đơn, tên món, số ly                                       | Không tìm thấy đơn. Không phân biệt chữ hoa, chữ thường                     |
| 4. Đo hiệu năng    | n = 5000, 10000, 20000              | Bảng thời gian chạy bản cũ và bản mới (ms)                      | Không chạy bản cũ với 200.000 đơn                                           |
| 5. Thoát           | Số 5 (str)                          | Đã chốt ca. Hẹn gặp lại!                                        | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.               |

### Các trường hợp đặc biệt

- Sổ rỗng: report_fast trả về `(0, 0, None, 0, [])`.
- top = 0: danh sách đơn gần nhất rỗng.
- top lớn hơn số đơn: lấy tất cả đơn hiện có.
- Hai món bằng số ly: chọn món xuất hiện trước trong sổ.
- Báo cáo không được làm thay đổi sổ đơn ban đầu.
- Dữ liệu nhập sai không được làm chương trình dừng.

## 2. Các đoạn của report_slow

Gọi:

- n: Số đơn hàng.
- d: Số món khác nhau.

| Đoạn | Việc làm              | Thao tác list           | Số bước theo n, d                                                                 | Big-O         |
| ---- | --------------------- | ----------------------- | --------------------------------------------------------------------------------- | ------------- |
| 1    | Tìm các món khác nhau | `in`, nối list bằng `+` | Duyệt n đơn, mỗi lần tìm kiếm tối đa d phần tử; có thêm sao chép khi thêm món mới | O(n × d + d²) |
| 2    | Tính số ly từng món   | Duyệt lồng nhau         | d món, mỗi món duyệt n đơn                                                        | O(n × d)      |
| 3    | Tính tổng số ly       | Duyệt list              | n lần cộng số ly                                                                  | O(n)          |
| 4    | Lấy mã đơn gần nhất   | `insert(0, ...)`        | n lần chèn, mỗi lần phải dịch chuyển các phần tử cũ                               | O(n²)         |
| 5    | Xóa đơn thừa          | `pop()`                 | Xóa từ cuối list tối đa n lần                                                     | O(n)          |

### Đoạn làm bản cũ chậm nhất

Đoạn gây chậm nhất là:

```python
recent = []

for order in orders:
    recent.insert(0, order[0])
```

Nguyên nhân: `insert(0, ...)` luôn chèn phần tử vào đầu list. Mỗi lần chèn, Python phải dịch chuyển các phần tử đang có sang bên phải.

Ví dụ:

- Lần 1: dịch chuyển 0 phần tử.
- Lần 2: dịch chuyển 1 phần tử.
- Lần 3: dịch chuyển 2 phần tử.
- Lần n: dịch chuyển n - 1 phần tử.

Tổng số lần dịch chuyển:

n(n - 1) / 2

Vì vậy, độ phức tạp của đoạn này là O(n²).

Khi số đơn tăng lên, số lần dịch chuyển tăng rất nhanh, khiến chương trình chạy chậm.

Ngoài ra, nối list bằng `+` cũng tốn thời gian vì mỗi lần nối phải tạo list mới và sao chép các phần tử cũ.

## 3. Thiết kế report_fast

### Ý tưởng tối ưu

Thay vì duyệt lại toàn bộ sổ cho từng món như bản cũ, sử dụng hai list song song:

- `drinks`: Lưu tên các món khác nhau theo thứ tự xuất hiện.
- `counts`: Lưu tổng số ly tương ứng với từng món.

Ví dụ:

```python
drinks = ["Bạc xỉu", "Trà đào cam sả", "Cold brew"]
counts = [5, 4, 2]
```

Hai list có cùng số lượng phần tử và liên kết với nhau bằng chỉ số.

### Các bước thực hiện

**Bước 1: Khởi tạo dữ liệu**

```python
drinks = []
counts = []
total = 0
```

**Bước 2: Duyệt sổ đơn một lần**

Với mỗi đơn:

- Cộng số ly vào tổng.
- Dùng `drinks.index()` tìm vị trí món.
- Nếu món đã tồn tại, cộng số ly vào `counts` tương ứng.
- Nếu món chưa tồn tại, thêm món vào `drinks` và số ly vào `counts`.

**Bước 3: Tìm món bán chạy nhất**

Duyệt list `counts`, tìm số ly lớn nhất.

Chỉ cập nhật khi số ly mới lớn hơn số ly hiện tại:

```python
if counts[i] > best_cups:
    best = drinks[i]
    best_cups = counts[i]
```

Dùng `>` thay vì `>=` để nếu hai món bằng số ly thì giữ món xuất hiện trước.

**Bước 4: Lấy các đơn gần nhất**

```python
if top <= 0:
    recent = []
else:
    recent = [order[0] for order in orders[-top:]][::-1]
```

- `orders[-top:]`: Lấy top đơn cuối cùng.
- `[::-1]`: Đảo ngược để đơn mới nhất đứng trước.
- Kiểm tra top bằng 0 trước vì `orders[-0:]` sẽ lấy toàn bộ list.

**Bước 5: Trả về kết quả**

```python
return total, len(drinks), best, best_cups, recent
```

### Ưu điểm

- Không gọi `report_slow`.
- Không sử dụng `insert(0, ...)`, `pop(0)`.
- Không nối list bằng `+` trong vòng lặp.
- Không sử dụng `dict`, `set`.
- Không làm thay đổi sổ đơn ban đầu.
- Giữ đúng thứ tự xuất hiện của các món.
- Kết quả giống bản cũ trong các trường hợp kiểm thử.

## 4. Big-O và số đo

### 4.1. So sánh độ phức tạp

| Bản         | Big-O thời gian                        | Bộ nhớ phụ |
| ----------- | -------------------------------------- | ---------- |
| report_slow | O(n² + n × d + d²), tổng quát là O(n²) | O(n + d)   |
| report_fast | O(n × d + top)                         | O(d + top) |

Giải thích:

- `report_slow`: Có thao tác `insert(0, ...)` làm phát sinh O(n²).
- `report_fast`: Mỗi đơn tìm món bằng `index()`, tốn tối đa O(d). Với n đơn, tốn O(n × d). Lấy top đơn gần nhất tốn O(top).
- Bộ nhớ phụ của bản mới gồm hai list `drinks`, `counts` và list `recent`.

Với bài này chỉ có 30 món khác nhau nên d được giới hạn. Vì vậy, `report_fast` có thời gian thực thi gần tuyến tính O(n) khi top cố định.

### 4.2. Đo hiệu năng

Phiên bản Python: Điền kết quả từ `python --version`.

Máy đo: Điền cấu hình CPU và RAM của máy đang sử dụng.

Nhận xét:

- Khi số đơn tăng, bản cũ tăng thời gian nhanh do có thao tác chèn đầu list.
- Bản mới tăng thời gian chậm hơn do không còn thao tác dịch chuyển toàn bộ list.
- Bản mới phù hợp hơn với sổ đơn có số lượng lớn.

## Nghiên cứu mở rộng

### 1. Cách đo thời gian đáng tin

Có hai cách đo được sử dụng:

**Cách 1: time.perf_counter()**

- Là đồng hồ đo thời gian có độ phân giải cao.
- Gọi một lần trước và một lần sau khi chạy hàm.
- Lấy hiệu hai giá trị để biết thời gian thực thi.
- Thực hiện 20 lần đo riêng biệt để có nhiều kết quả so sánh.

Ví dụ:

```python
start = time.perf_counter()

report_fast(orders, 3)

end = time.perf_counter()

elapsed = end - start
```

**Cách 2: timeit.repeat()**

- Cho phép chạy một đoạn code nhiều lần.
- `repeat=5`: Đo 5 đợt.
- `number=10`: Mỗi đợt chạy hàm 10 lần.
- Trả về danh sách 5 kết quả thời gian, đơn vị giây.

Ví dụ:

```python
times = timeit.repeat(
    lambda: report_fast(orders, 3),
    repeat=5,
    number=10
)
```

Muốn tính thời gian trung bình cho một lần chạy:

```python
average_ms = (elapsed / 10) * 1000
```

### 2. Kết quả thực nghiệm trên 50.000 đơn

### 3. Giải thích kết quả

Không nên chỉ đo một lần vì thời gian thực thi có thể thay đổi do nhiều yếu tố:

- CPU đang chạy các chương trình khác.
- Hệ điều hành thực hiện các tiến trình nền.
- Bộ nhớ và bộ nhớ đệm ảnh hưởng đến tốc độ xử lý.
- Máy tính có thể thay đổi xung nhịp CPU tùy tải và nhiệt độ.
- Các lần chạy đầu tiên có thể chịu ảnh hưởng của việc khởi tạo và bộ nhớ đệm.

**Tại sao lấy giá trị nhỏ nhất?**

Giá trị nhỏ nhất thường ít bị ảnh hưởng bởi các tiến trình khác làm gián đoạn chương trình. Nó giúp ước lượng tốc độ tốt nhất mà máy có thể thực hiện trong điều kiện đo.

**Tại sao lấy trung vị?**

Trung vị là giá trị nằm giữa khi sắp xếp các lần đo. Nó ít bị ảnh hưởng bởi một vài lần đo có thời gian bất thường quá cao hoặc quá thấp.

Nên sử dụng nhiều lần đo và xem xét cả giá trị nhỏ nhất, lớn nhất và trung vị thay vì kết luận dựa trên một lần đo duy nhất.

### 4. Kết luận

Qua bài thực nghiệm, thao tác `insert(0, ...)` là nguyên nhân chính khiến `report_slow` chậm khi số lượng đơn tăng lớn.

`report_fast` thay thế cách chèn đầu list bằng slicing và đảo ngược list, đồng thời sử dụng hai list song song để thống kê số ly của từng món.

Nhờ đó, thời gian xử lý giảm đáng kể khi số đơn tăng. Việc sử dụng `perf_counter()` và `timeit.repeat()` giúp kết quả đo có độ tin cậy tốt hơn.
