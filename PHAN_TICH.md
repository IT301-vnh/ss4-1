
# PHÂN TÍCH BÀI TẬP 05 - TRÒ CHƠI LÌ XÌ

## 1. Phân tích bài toán

Người chơi cần di chuyển từ vị trí bắt đầu đến đích.
Mỗi lần di chuyển được phép đi 1 ô hoặc 2 ô.

Yêu cầu: Tính số cách di chuyển khác nhau để đến đích
khi bản đồ có `n` ô.

## 2. Phân tích code cũ

Code ban đầu:

```python
def route_count(cells):
    if cells <= 1:
        return cells

    return route_count(cells - 1) + route_count(cells - 2)
```

Code cũ có hai lỗi:

- Khi `cells = 0`, hàm trả về 0 trong khi đáp án đúng phải là 1.
- Khi `cells < 0`, hàm trả về số âm thay vì 0.

Ngoài ra, hàm đệ quy gọi lại nhiều trạng thái giống nhau.
Điều này khiến chương trình thực hiện nhiều phép tính lặp.

## 3. Phân tích các trường hợp

### Trường hợp 1: Bản đồ có 0 ô

Người chơi đã ở đích nên có đúng 1 cách.

Kết quả: 1.

### Trường hợp 2: Bản đồ có 1 ô

Người chơi chỉ có thể đi 1 bước.

Kết quả: 1.

### Trường hợp 3: Bản đồ có 2 ô

Có hai cách:

- Đi 1 ô rồi đi tiếp 1 ô.
- Đi thẳng 2 ô.

Kết quả: 2.

### Trường hợp 4: Bản đồ có 3 ô

Có ba cách:

- 1 + 1 + 1.
- 1 + 2.
- 2 + 1.

Kết quả: 3.

## 4. Công thức truy hồi

Gọi F(n) là số cách đi đến đích khi còn n ô.

Công thức:

- Nếu n < 0: F(n) = 0.
- Nếu n = 0: F(n) = 1.
- Nếu n = 1: F(n) = 1.
- Nếu n > 1: F(n) = F(n-1) + F(n-2).

Giải thích:

Để đến đích, bước cuối cùng người chơi có thể:

- Đi từ vị trí còn cách đích 1 ô.
- Đi từ vị trí còn cách đích 2 ô.

Vì vậy, tổng số cách là tổng của hai trường hợp trên.

## 5. Giải pháp tối ưu

Sử dụng kỹ thuật Memoization với thư viện `lru_cache`.

Memoization giúp lưu lại kết quả đã tính.
Khi gặp lại một trạng thái, chương trình lấy kết quả
đã lưu thay vì tính toán lại.

Code sau khi sửa:

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def route_count(cells):
    if cells < 0:
        return 0

    if cells == 0:
        return 1

    if cells == 1:
        return 1

    return route_count(cells - 1) + route_count(cells - 2)
```

## 6. Phân tích độ phức tạp

### Code đệ quy ban đầu

- Độ phức tạp thời gian: O(2^n).
- Độ phức tạp không gian: O(n) do ngăn xếp đệ quy.

Nguyên nhân: Nhiều trạng thái bị tính toán lặp lại.

### Code sau khi tối ưu

- Độ phức tạp thời gian: O(n).
- Độ phức tạp không gian: O(n).

Nguyên nhân: Mỗi trạng thái chỉ cần tính một lần
và kết quả được lưu trong bộ nhớ đệm.

## 7. Kết quả kiểm tra

| Số ô | Số cách đi |
|---|---:|
| 0 | 1 |
| 1 | 1 |
| 2 | 2 |
| 3 | 3 |
| 5 | 8 |
| 10 | 89 |
| 40 | 165580141 |
| 80 | 37889062373143906 |

## 8. Kết luận

Sau khi sửa lỗi điều kiện dừng và sử dụng Memoization,
chương trình đã tính đúng số cách di chuyển.

Giải pháp mới giảm độ phức tạp thời gian từ O(2^n)
xuống O(n), giúp chương trình xử lý được bản đồ có
80 ô nhanh chóng và hiệu quả.
