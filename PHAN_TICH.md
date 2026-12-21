# Đề xuất và phân tích giải pháp: giá bị trùng trong lô

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `duplicated_prices_v1` | `prices: list[int \| float]` — danh sách giá (nghìn đồng) của các món trong lô hàng | `list` tăng dần gồm các giá xuất hiện từ 2 lần trở lên, mỗi giá đúng 1 lần; **không sửa** `prices`. Ví dụ: `[149, 99, 259, 99, 389, 149, 75, 99, 459]` → `[99, 149]`. | **Bẫy 1 (trùng nhiều lần):** `[7, 7, 7, 7]` → `[7]`.<br>**Bẫy 2 (không có trùng):** `[]`, `[5]`, `[3, 1, 2]` → `[]`.<br>**Bẫy 3 (thứ tự kết quả):** `[149, 99, 149, 99]` và `[99, 149, 99, 149]` → `[99, 149]`.<br>**Bẫy 4 (không sửa lô):** `prices` giữ nguyên sau khi gọi.<br>**Bẫy 5 (2.001 món đã xếp):** trả về `[1999]` nhưng quá chậm (~2,79s / 50 lần gọi). |
| `duplicated_prices_v2` | `prices: list[int \| float]` — danh sách giá (nghìn đồng) của các món trong lô hàng | `list` tăng dần gồm các giá xuất hiện từ 2 lần trở lên, mỗi giá đúng 1 lần; **không sửa** `prices`. Ví dụ: `[149, 99, 259, 99, 389, 149, 75, 99, 459]` → `[99, 149]`. | **Bẫy 1 (trùng nhiều lần):** `[7, 7, 7, 7]` → `[7]`.<br>**Bẫy 2 (không có trùng):** `[]`, `[5]`, `[3, 1, 2]` → `[]`.<br>**Bẫy 3 (thứ tự kết quả):** `[149, 99, 149, 99]` và `[99, 149, 99, 149]` → `[99, 149]`.<br>**Bẫy 4 (không sửa lô):** `prices` giữ nguyên sau khi gọi (chỉ sắp xếp bản sao `data`).<br>**Bẫy 5 (2.001 món đã xếp):** trả về `[1999]`, đạt **0,0072s / 50 lần gọi** (< 1s). |
| `report` | `prices: list[int \| float]` — danh sách giá (nghìn đồng) của các món trong lô hàng | Chuỗi `str` dùng `duplicated_prices_v2`: `"Giá bị trùng: 99, 149"` (các giá nối bằng `", "`, tăng dần). | **Bẫy 1:** `"Giá bị trùng: 7"`.<br>**Bẫy 2:** `"Không có giá trùng"`.<br>**Bẫy 3:** `"Giá bị trùng: 99, 149"`.<br>**Bẫy 4:** `prices` giữ nguyên.<br>**Bẫy 5:** `"Giá bị trùng: 1999"`, xong trong ~0,0072s (< 1s). |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

**Ý tưởng (Duyệt vét cạn + chèn có thứ tự):**
Duyệt từng phần tử `prices[i]` trong lô. Trước hết kiểm tra xem giá đó đã từng xuất hiện ở phía trước (`0 .. i - 1`) chưa để tránh xử lý lặp lại khi một giá trùng nhiều lần. Nếu chưa, quét phía sau (`i + 1 .. n - 1`) để xem có bản sao nào không; nếu có thì chèn giá đó vào đúng vị trí tăng dần trong list `result`. Giải pháp này không cần sao chép toàn bộ lô nên bộ nhớ phụ tối thiểu, nhưng luôn tốn $O(n^2)$ phép so sánh ngay cả khi lô đã xếp.

**Minh họa trên ví dụ `[149, 99, 259, 99, 389, 149, 75, 99, 459]`:**
- `i = 0` (`149`): chưa gặp trước đó, tìm thấy bản sao ở `j = 5` → chèn `149` → `result = [149]`.
- `i = 1` (`99`): chưa gặp trước đó, tìm thấy bản sao ở `j = 3` → chèn `99` trước `149` → `result = [99, 149]`.
- `i = 2` (`259`), `i = 4` (`389`), `i = 6` (`75`), `i = 8` (`459`): không có bản sao phía sau → bỏ qua.
- `i = 3` (`99`), `i = 5` (`149`), `i = 7` (`99`): đã xuất hiện phía trước → bỏ qua.
- Kết quả cuối cùng: `[99, 149]`.

**Giải thuật từng bước:**
- **B1:** Gán `n = len(prices)`, khởi tạo `result = []`.
- **B2:** Lặp `i` từ `0` đến `n - 1`, gán `current = prices[i]`.
- **B3:** Kiểm tra `prices[k] == current` với `k` từ `0` đến `i - 1`. Nếu thấy trùng (`seen_before = True`), dừng vòng lặp và chuyển sang `i + 1` (quay về B2).
- **B4:** Tìm `prices[j] == current` với `j` từ `i + 1` đến `n - 1`. Nếu thấy trùng (`is_duplicate = True`), dừng vòng lặp.
- **B5:** Nếu `is_duplicate = True`, tìm vị trí `pos` đầu tiên sao cho `result[pos] >= current` rồi chèn `result.insert(pos, current)`.
- **B6:** Sau khi duyệt hết `i`, trả về `result`.

**Lưu đồ Giải pháp 1:**

```mermaid
flowchart TD
    A(["Bắt đầu: nhận prices"]) --> B["n = len(prices), result = []"]
    B --> C{"i < n ?"}
    C -- Không --> H(["Trả về result"])
    C -- Có --> D["current = prices[i]"]
    D --> E{"current đã xuất hiện<br/>ở 0 .. i-1 ?"}
    E -- Có --> I["i = i + 1"] --> C
    E -- Không --> F{"Có current ở<br/>i+1 .. n-1 ?"}
    F -- Không --> I
    F -- Có --> G["Chèn current vào đúng vị trí<br/>tăng dần trong result"]
    G --> I
```

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước, lưu đồ

**Ý tưởng (Sao chép + Insertion Sort + quét liền kề):**
Tạo một bản sao `data = prices[:]` để không làm thay đổi lô gốc. Dùng thuật toán **Sắp xếp chèn (Insertion Sort)** để sắp xếp `data` tăng dần — khi lô đã hoặc gần như đã xếp (đúng bối cảnh phần lớn lô hàng của shop trên Lazada), vòng lặp trong dừng ngay sau 1 phép so sánh nên chạy gần tuyến tính $O(n)$. Sau khi sắp xếp, các giá giống nhau sẽ đứng kề nhau, chỉ cần quét một lượt qua `data` để thu thập mỗi giá trùng đúng 1 lần theo thứ tự tăng dần.

**Minh họa trên ví dụ `[149, 99, 259, 99, 389, 149, 75, 99, 459]`:**
- Sao chép: `data = [149, 99, 259, 99, 389, 149, 75, 99, 459]`.
- Sau Insertion Sort: `data = [75, 99, 99, 99, 149, 149, 259, 389, 459]`.
- Quét liền kề:
  - `(75, 99)`: khác nhau.
  - `(99, 99)`: bằng nhau, `result` đang rỗng → thêm `99` (`[99]`).
  - `(99, 99)`: bằng nhau, bằng `result[-1]` (`99`) → bỏ qua.
  - `(99, 149)`: khác nhau.
  - `(149, 149)`: bằng nhau, khác `result[-1]` (`99`) → thêm `149` (`[99, 149]`).
  - Các cặp còn lại `(149, 259)`, `(259, 389)`, `(389, 459)`: khác nhau.
- Kết quả cuối cùng: `[99, 149]`.

**Giải thuật từng bước:**
- **B1:** Sao chép `data = prices[:]`, gán `n = len(data)`.
- **B2:** Lặp `i` từ `1` đến `n - 1` (Insertion Sort):
  - Gán `key = data[i]`, `j = i - 1`.
  - Trong khi `j >= 0` và `data[j] > key`: dời `data[j + 1] = data[j]`, giảm `j = j - 1`.
  - Đặt `data[j + 1] = key`.
- **B3:** Khởi tạo `result = []`.
- **B4:** Lặp `i` từ `0` đến `n - 2`: nếu `data[i] == data[i + 1]`, kiểm tra nếu `len(result) == 0` hoặc `result[-1] != data[i]` thì thêm `data[i]` vào cuối `result`.
- **B5:** Trả về `result`.

**Lưu đồ Giải pháp 2:**

```mermaid
flowchart TD
    A(["Bắt đầu: nhận prices"]) --> B["data = prices[:], n = len(data)"]
    B --> C["Insertion Sort trên data<br/>(i = 1 .. n-1)"]
    C --> D["result = [], i = 0"]
    D --> E{"i < n - 1 ?"}
    E -- Không --> H(["Trả về result"])
    E -- Có --> F{"data[i] == data[i+1] ?"}
    F -- Không --> I["i = i + 1"] --> E
    F -- Có --> G{"result rỗng hoặc<br/>result[-1] != data[i] ?"}
    G -- Không --> I
    G -- Có --> J["result.append(data[i])"] --> I
```

## 4. Số phép so sánh và số đo

Đo bằng hạt giống cố định `random.Random(42)`, dữ liệu sinh trong đoạn `[1, n // 2]` rồi tạo 3 dạng: **Đã xếp**, **Xáo trộn**, **Xếp ngược**. Thời gian trung bình mỗi lần gọi đo bằng `timeit` (5 lần lặp).

| Loại lô | n | Giải pháp 1 (số so sánh) | Giải pháp 2 (số so sánh) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---:|---:|---:|---:|---:|
| Đã xếp | 500 | 154,776 | 1,275 | 2.165 | 0.045 |
| Đã xếp | 1,000 | 614,734 | 2,564 | 8.976 | 0.089 |
| Đã xếp | 2,000 | 2,478,044 | 5,113 | 53.177 | 0.178 |
| Xáo trộn | 500 | 117,441 | 63,175 | 1.622 | 2.060 |
| Xáo trộn | 1,000 | 461,195 | 243,146 | 8.349 | 9.043 |
| Xáo trộn | 2,000 | 1,828,155 | 980,313 | 30.107 | 34.521 |
| Xếp ngược | 500 | 146,379 | 125,283 | 2.582 | 3.966 |
| Xếp ngược | 1,000 | 557,189 | 500,644 | 7.695 | 17.110 |
| Xếp ngược | 2,000 | 2,270,382 | 2,001,322 | 32.448 | 70.451 |

**Thử nghiệm Bẫy 5** (`prices = list(range(2000)) + [1999]`, gọi 50 lần liên tiếp):
- Giải pháp 1 (`duplicated_prices_v1`): **2.7939 giây** (không đạt yêu cầu `< 1 giây`).
- Giải pháp 2 (`duplicated_prices_v2`): **0.0072 giây** (nhanh hơn ~388 lần, đạt yêu cầu `< 1 giây`).

**Khi `n` gấp đôi, số phép so sánh gấp mấy lần?**
- **Giải pháp 1:** tăng xấp xỉ **4 lần** ở mọi loại lô (đã xếp: `154,776 → 614,734 → 2,478,044`, tỉ lệ ~3,97× và 4,03×; xáo trộn: ~3,93× và 3,96×; xếp ngược: ~3,81× và 4,07×). Đây là dấu hiệu rõ rệt của $O(n^2)$ không thích ứng với dữ liệu.
- **Giải pháp 2:**
  - Lô **đã xếp**: tăng đúng xấp xỉ **2 lần** (`1,275 → 2,564 → 5,113`, tỉ lệ ~2,01× và 1,99×) → đúng hành vi tuyến tính $O(n)$.
  - Lô **xáo trộn**: tăng xấp xỉ **4 lần** (`63,175 → 243,146 → 980,313`, tỉ lệ ~3,85× và 4,03×) → $O(n^2)$.
  - Lô **xếp ngược**: tăng xấp xỉ **4 lần** (`125,283 → 500,644 → 2,001,322`, tỉ lệ ~4,00× và 4,00×) → $O(n^2)$.

**Phiên bản Python, máy đo:**
- Python: `3.14.5`
- Hệ điều hành & kiến trúc: `macOS-26.6.2-arm64-arm-64bit-Mach-O` (Apple Silicon `arm64`)

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (`v1` — vét cạn + chèn tăng dần) | Giải pháp 2 (`v2` — Insertion Sort + quét liền kề) |
|---|---|---|
| Thời gian (Big-O) | Tốt nhất: $O(n^2)$<br>Xấu nhất: $O(n^2)$ | Tốt nhất (đã xếp): $O(n)$<br>Xấu nhất (xếp ngược): $O(n^2)$ |
| Bộ nhớ phụ (Big-O) | $O(1)$ ngoài list kết quả `result` | $O(n)$ để tạo bản sao `data = prices[:]` |
| Kết quả đo | Đã xếp `n = 2000`: 2,478,044 so sánh (~53.18 ms).<br>Bẫy 5 (50 lần): **2.7939s** (vượt ngưỡng 1s).<br>Xếp ngược `n = 2000`: 32.45 ms. | Đã xếp `n = 2000`: 5,113 so sánh (~0.18 ms).<br>Bẫy 5 (50 lần): **0.0072s** (nhanh hơn ~388×).<br>Xếp ngược `n = 2000`: 70.45 ms (chậm hơn `v1` do dịch chuyển phần tử). |
| Dễ đọc, dễ bảo trì | Hai vòng lặp kiểm tra `seen_before`/`is_duplicate` + chèn đúng vị trí, logic khá trực quan nhưng có 3 vòng lặp con. | Tách rõ 2 pha kinh điển (sắp xếp chèn → quét kề nhau), dễ đọc, dễ tái sử dụng và bảo trì. |
| Phù hợp bối cảnh | Kém phù hợp: phần lớn lô hàng của người bán Lazada đã được xếp sẵn nhưng `v1` vẫn quét $O(n^2)$, gây trễ rõ rệt khi bấm "Kiểm tra lô". | Rất phù hợp: tận dụng trực tiếp việc phần lớn lô đã xếp để đạt $O(n)$, phản hồi gần như tức thì (~0.18 ms/lô 2.000 món). |

## 6. Lựa chọn và lý do

**Chọn Giải pháp 2 (`duplicated_prices_v2` — sao chép + Insertion Sort + quét liền kề) cho `report(prices)`.**

Lý do dựa trên bảng so sánh:
1. **Đúng bối cảnh nghiệp vụ:** Phần lớn lô hàng được xuất từ phần mềm bán hàng nên đã xếp sẵn theo giá. Giải pháp 2 có độ phức tạp tốt nhất $O(n)$, ở `n = 2000` đã xếp chỉ tốn **5,113** phép so sánh (~**0.178 ms**), nhanh hơn Giải pháp 1 (~**53.177 ms**) gần **300 lần**.
2. **Đạt yêu cầu hiệu năng (Bẫy 5):** Với 50 lần gọi trên lô 2.001 món đã xếp, Giải pháp 2 hoàn thành trong **0.0072 giây** (< 1s), trong khi Giải pháp 1 mất **2.7939 giây** (không đạt).
3. **Đánh đổi bộ nhớ và trường hợp xấu chấp nhận được:** Giải pháp 2 tốn thêm $O(n)$ bộ nhớ phụ cho bản sao (vài nghìn số nguyên chỉ chiếm vài chục KB) và chậm hơn `v1` ở lô xếp ngược (70 ms so với 32 ms ở `n = 2000`), nhưng vì lô xếp ngược rất hiếm trong thực tế còn lô đã xếp chiếm đa số, lợi ích tốc độ vượt trội hoàn toàn xứng đáng.

## 7. Chạy tay ví dụ

Ví dụ: `prices = [149, 99, 259, 99, 389, 149, 75, 99, 459]` (`n = 9`).

### Giải pháp 1 (`duplicated_prices_v1`)

| `i` | `current` | Số so sánh `seen_before` | Số so sánh `is_duplicate` | Số so sánh chèn `result` | Tổng bước | `result` sau bước |
|---:|---:|---:|---:|---:|---:|---|
| 0 | 149 | 0 | 5 (`j=1..5`, gặp `149` ở `j=5`) | 0 | 5 | `[149]` |
| 1 | 99 | 1 | 2 (`j=2..3`, gặp `99` ở `j=3`) | 1 (`149 < 99` sai) | 4 | `[99, 149]` |
| 2 | 259 | 2 | 6 (`j=3..8`, không gặp) | 0 | 8 | `[99, 149]` |
| 3 | 99 | 2 (gặp ở `k=1` → bỏ qua) | 0 | 0 | 2 | `[99, 149]` |
| 4 | 389 | 4 | 4 (`j=5..8`, không gặp) | 0 | 8 | `[99, 149]` |
| 5 | 149 | 1 (gặp ở `k=0` → bỏ qua) | 0 | 0 | 1 | `[99, 149]` |
| 6 | 75 | 6 | 2 (`j=7..8`, không gặp) | 0 | 8 | `[99, 149]` |
| 7 | 99 | 2 (gặp ở `k=1` → bỏ qua) | 0 | 0 | 2 | `[99, 149]` |
| 8 | 459 | 8 | 0 | 0 | 8 | `[99, 149]` |

- **Tổng số phép so sánh Giải pháp 1:** $5 + 4 + 8 + 2 + 8 + 1 + 8 + 2 + 8 = \mathbf{46}$.
- **Kết quả trả về:** `[99, 149]`.

### Giải pháp 2 (`duplicated_prices_v2`)

**Pha 1 — Insertion Sort trên bản sao `data`:**

| `i` | `key` | Số so sánh | `data` sau bước |
|---:|---:|---:|---|
| 1 | 99 | 1 | `[99, 149, 259, 99, 389, 149, 75, 99, 459]` |
| 2 | 259 | 1 | `[99, 149, 259, 99, 389, 149, 75, 99, 459]` |
| 3 | 99 | 3 | `[99, 99, 149, 259, 389, 149, 75, 99, 459]` |
| 4 | 389 | 1 | `[99, 99, 149, 259, 389, 149, 75, 99, 459]` |
| 5 | 149 | 3 | `[99, 99, 149, 149, 259, 389, 75, 99, 459]` |
| 6 | 75 | 6 | `[75, 99, 99, 149, 149, 259, 389, 99, 459]` |
| 7 | 99 | 5 | `[75, 99, 99, 99, 149, 149, 259, 389, 459]` |
| 8 | 459 | 1 | `[75, 99, 99, 99, 149, 149, 259, 389, 459]` |

- Số phép so sánh Pha 1: $1 + 1 + 3 + 1 + 3 + 6 + 5 + 1 = \mathbf{21}$.

**Pha 2 — Quét liền kề trên `data = [75, 99, 99, 99, 149, 149, 259, 389, 459]`:**

| `i` | Cặp `(data[i], data[i+1])` | So sánh `==` | So sánh `result[-1] != data[i]` | `result` sau bước |
|---:|---|---:|---:|---|
| 0 | `(75, 99)` | 1 (khác) | 0 | `[]` |
| 1 | `(99, 99)` | 1 (bằng) | 0 (`result` rỗng) | `[99]` |
| 2 | `(99, 99)` | 1 (bằng) | 1 (`99 != 99` sai → bỏ qua) | `[99]` |
| 3 | `(99, 149)` | 1 (khác) | 0 | `[99]` |
| 4 | `(149, 149)` | 1 (bằng) | 1 (`99 != 149` đúng → thêm) | `[99, 149]` |
| 5 | `(149, 259)` | 1 (khác) | 0 | `[99, 149]` |
| 6 | `(259, 389)` | 1 (khác) | 0 | `[99, 149]` |
| 7 | `(389, 459)` | 1 (khác) | 0 | `[99, 149]` |

- Số phép so sánh Pha 2: $8 + 2 = \mathbf{10}$.
- **Tổng số phép so sánh Giải pháp 2:** $21 + 10 = \mathbf{31}$.
- **Kết quả trả về:** `[99, 149]`.
