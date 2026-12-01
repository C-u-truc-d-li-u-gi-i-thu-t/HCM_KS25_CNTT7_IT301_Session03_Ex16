# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào | Kết quả thông thường | Trường hợp biên |
|---|---|---|---|
| `choose_count_v1(n, k)` | `n`, `k`: số nguyên | Số cách chọn k hộp trong n hộp (`int`) | `k < 0`, `k > n` hoặc `n < 0`: `0`; `k == 0` hoặc `k == n`: `1`. |
| `choose_count_v2(n, k)` | `n`, `k`: số nguyên | Cùng kết quả với v1, dùng cách nhân chia số nguyên | Cùng quy tắc biên như v1. |
| `prize_message(n, k)` | `n`, `k`: số nguyên | Chuỗi thông báo có số cách chọn | `n <= 0` hoặc `k <= 0`: dữ liệu không hợp lệ; `k > n`: thông báo không đủ ô. |

`choose_count_v1/v2` định nghĩa cả `n=0,k=0` là 1 cách. Riêng giao diện trò chơi từ chối `n=0` và `k=0` theo yêu cầu nghiệp vụ.

## 2. Giải pháp 1: đệ quy Pascal

**Ý tưởng:** Xét hộp cuối cùng: các cách chọn có chứa hộp đó tương ứng với chọn `k-1` hộp từ `n-1`; các cách không chứa nó tương ứng với chọn `k` hộp từ `n-1`. Cộng hai kết quả để được `C(n,k)`.

**Ví dụ:** `C(5,2) = C(4,1) + C(4,2)`. Các trường hợp cơ sở `C(n,0)` và `C(n,n)` đều bằng 1.

**Mã giả:**

```text
nếu k < 0 hoặc k > n: trả 0
nếu k = 0 hoặc k = n: trả 1
trả choose(n-1,k-1) + choose(n-1,k)
```

**Ba câu hỏi kiểm tra:** Trường hợp cơ sở là `k=0` hoặc `k=n` (và miền ngoài khoảng trả 0). Kết quả nhỏ được ghép bằng tổng của nhánh chọn hộp cuối và nhánh bỏ hộp cuối. Mỗi lời gọi giảm `n` đi 1, nên cuối cùng chạm trường hợp cơ sở. Độ sâu stack lớn nhất là O(n), tối đa cỡ n lời gọi.

Cách này tính lặp nhiều bài toán con; dùng để so sánh, không chọn cho bản đồ lớn.

## 3. Giải pháp 2: nhân chia tuần tự

**Ý tưởng:** Dùng `C(n,k)=C(n,n-k)` để chỉ lặp `r=min(k,n-k)` bước. Tính lần lượt tích các thừa số của công thức tổ hợp; sau mỗi bước phép chia là chia hết, nên chỉ dùng số nguyên và không mất độ chính xác.

**Ví dụ:** `C(5,2)`: `r=2`; bắt đầu `result=1`. Bước 1: `1*4//1=4`. Bước 2: `4*5//2=10`.

**Mã giả:**

```text
nếu k ngoài 0..n: trả 0
nếu k = 0 hoặc k = n: trả 1
r = min(k, n-k)
result = 1
cho i từ 1 đến r:
    result = result * (n-r+i) // i
trả result
```

Không đệ quy, nên không có call stack tăng theo n. Có r bước lặp và chỉ giữ vài số nguyên.

## 4. Đo thời gian và số lời gọi

Đo bằng `timeit.repeat`, một lần tính cho mỗi lần đo, lặp 5 lần; lấy thời gian nhỏ nhất để giảm nhiễu do tiến trình nền. Số lời gọi v1 được đếm bằng một bản đệ quy tương đương có bộ đếm; v2 có r vòng lặp.

| Kích thước (n,k) | GP1 (giây) | GP2 (giây) | Lời gọi GP1 | Bước GP2 |
|---|---:|---:|---:|---:|
| (16,8) | 0.00219410 | 0.00000090 | 25,739 | 8 |
| (18,9) | 0.00981380 | 0.00000160 | 97,239 | 9 |
| (20,10) | 0.03690910 | 0.00000090 | 369,511 | 10 |
| (22,11) | 0.13760740 | 0.00000100 | 1,410,863 | 11 |

Môi trường đo: Python 3.12.4, Windows 11 64-bit, AMD Ryzen 7 7435HS.

## 5. So sánh

| Tiêu chí | Giải pháp 1: đệ quy Pascal | Giải pháp 2: nhân chia |
|---|---|---|
| Thời gian (Big-O) | O(2^n) xấu nhất; số lời gọi tăng nhanh | O(min(k,n-k)) phép toán số nguyên |
| Bộ nhớ phụ, gồm call stack | O(n) stack | O(1) biến phụ |
| Kết quả đo | 0.0022 giây ở (16,8), tăng tới 0.1376 giây ở (22,11) | Khoảng 0.000001 giây trong các phép đo nhỏ |
| Dễ đọc, dễ bảo trì | Công thức ngắn, thể hiện trực tiếp quan hệ tổ hợp nhưng cây gọi khó theo dõi | Vòng lặp ngắn; cần giải thích công thức và tính chia hết |
| Phù hợp với bối cảnh | Không phù hợp 300 chọn 150 do số lời gọi bùng nổ | Phù hợp; chỉ cần 150 bước, số nguyên Python giữ kết quả chính xác |

`prize_message` dùng GP2 để đáp ứng mốc 40 chọn 20 và 300 chọn 150 trong 2 giây. `@lru_cache` giữ lại kết quả thông báo theo cặp `(n,k)` đã gọi; bộ nhớ cache tăng theo số cặp đầu vào khác nhau qua thời gian chạy.

## 6. Chạy tay với 5 hộp chọn 2

**GP1 (đệ quy):** `C(5,2)` tách thành `C(4,1)` và `C(4,2)`. Lá `C(n,0)` và `C(n,n)` trả 1. Tổng số lời gọi trong cây, tính cả lặp: 19. Có 11 trạng thái `(n,k)` khác nhau; một số trạng thái như `C(3,1)` và `C(2,1)` bị tính lại.

```text
C(5,2)
├── C(4,1)
│   ├── C(3,0) = 1
│   └── C(3,1)
│       ├── C(2,0) = 1
│       └── C(2,1)
│           ├── C(1,0) = 1
│           └── C(1,1) = 1
└── C(4,2)
    ├── C(3,1)  [trạng thái đã tính ở nhánh trái]
    └── C(3,2)
        ├── C(2,1)  [trạng thái đã tính]
        └── C(2,2) = 1
```

Tính kết quả: `C(4,1)=4`, `C(4,2)=6`, nên `C(5,2)=10`.

**GP2 (nhân chia):** `r=min(2,3)=2`; khởi tạo 1, sau bước 1 được 4, sau bước 2 được 10. Có 2 bước lặp, không có bài toán con bị tính lại.
