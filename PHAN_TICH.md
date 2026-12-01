# Phân tích và thiết kế: kiểm tra mã vận đơn trùng

Ký hiệu: `n` = số vận đơn trong lô (độ dài list `codes`). "Trùng" nghĩa là bằng nhau **sau khi** `normalize_code` (bỏ khoảng trắng hai đầu, đổi sang chữ hoa).

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `has_duplicate_v1(codes)` | `codes: list[str]` | `bool`: `True` nếu có ít nhất hai mã trùng sau chuẩn hóa, ngược lại `False`. VD lô 5 mã khác nhau → `False` | **Bẫy 1**: `["SPX0001", " spx0002", "SPX0003", "SPX0002 "]` → `True`. **Bẫy 2**: `["SPX0009", "SPX0001", "SPX0002", "SPX0009"]` → `True` (so mọi cặp nên không bỏ sót). **Bẫy 3**: `codes` không bị sửa (chỉ đọc). **Bẫy 4**: `[]` → `False`, `["SPX0001"]` → `False`. **Bẫy 5**: 100.000 mã → `False` nhưng chậm (~5 tỉ cặp), vì vậy không dùng cho thông báo |
| `has_duplicate_v2(codes)` | `codes: list[str]` | `bool`, giống hệt v1 | **Bẫy 1**: `True`. **Bẫy 2**: `True` (sau khi sắp xếp, hai `SPX0009` đứng cạnh nhau). **Bẫy 3**: `codes` không bị sửa vì sắp xếp trên **bản sao** (`sorted`, không dùng `codes.sort()`). **Bẫy 4**: `[]` → `False`, 1 mã → `False`. **Bẫy 5**: 100.000 mã → `False` trong ~0,01 giây |
| `print_check_message(codes)` | `codes: list[str]` | `str`: `"Không có mã trùng, in {n} vận đơn."` hoặc `"Phát hiện mã vận đơn trùng, dừng in."` | **Bẫy 1, 2**: `"Phát hiện mã vận đơn trùng, dừng in."`. **Bẫy 3**: `codes` giữ nguyên. **Bẫy 4**: `[]` → `"Chưa có vận đơn để in."`; `["SPX0001"]` → `"Không có mã trùng, in 1 vận đơn."`. **Bẫy 5**: `"Không có mã trùng, in 100000 vận đơn."` trong < 3 giây |

## 2. Giải pháp 1: so từng cặp (vét cạn)

**Ý tưởng:** Lấy lần lượt từng mã `i`, chuẩn hóa nó, rồi so với mọi mã `j` đứng **sau** nó (`j > i`), cũng đã chuẩn hóa. Gặp cặp bằng nhau thì trả `True` ngay; xét hết mọi cặp mà không gặp thì trả `False`. Vì so **mọi cặp** chứ không chỉ cặp đứng cạnh nhau, mã trùng ở hai đầu lô vẫn bị phát hiện.

**Minh họa** trên lô nhập tay `["SPX0001", " spx0002", "SPX0003", "SPX0002 "]`:

- i = 0 (`SPX0001`): so với `SPX0002`, `SPX0003`, `SPX0002` → không trùng.
- i = 1 (`" spx0002"` → `SPX0002`): so với `SPX0003` → khác; so với `"SPX0002 "` → `SPX0002` → **trùng** → trả `True`.

**Mã giả:**

```
HÀM has_duplicate_v1(codes):
    n ← độ dài codes
    VỚI i TỪ 0 ĐẾN n-1:
        hien_tai ← normalize(codes[i])
        VỚI j TỪ i+1 ĐẾN n-1:
            NẾU hien_tai = normalize(codes[j]): TRẢ VỀ True
    TRẢ VỀ False
```

## 3. Giải pháp 2: chuẩn hóa, sắp xếp bản sao rồi so mã liền kề

**Ý tưởng:** Tạo một **list mới** gồm các mã đã chuẩn hóa rồi sắp xếp list mới đó (list gốc không đụng tới). Sau khi sắp xếp, các mã bằng nhau luôn đứng **cạnh nhau**, nên chỉ cần duyệt một lượt, so mỗi mã với mã ngay sau nó. Chỉ so mã liền kề trong list **gốc** sẽ bỏ sót bẫy 2; trong list **đã sắp xếp** thì đủ.

**Minh họa** trên lô nhập tay:

- Chuẩn hóa: `["SPX0001", "SPX0002", "SPX0003", "SPX0002"]`.
- Sắp xếp bản sao: `["SPX0001", "SPX0002", "SPX0002", "SPX0003"]`.
- So liền kề: (`SPX0001`, `SPX0002`) khác; (`SPX0002`, `SPX0002`) **trùng** → trả `True`.
- List `codes` gốc vẫn là `["SPX0001", " spx0002", "SPX0003", "SPX0002 "]`.

**Mã giả:**

```
HÀM has_duplicate_v2(codes):
    da_sap_xep ← sắp_xếp( [normalize(c) cho mỗi c trong codes] )   # list mới
    VỚI k TỪ 0 ĐẾN độ_dài(da_sap_xep) - 2:
        NẾU da_sap_xep[k] = da_sap_xep[k+1]: TRẢ VỀ True
    TRẢ VỀ False
```

## 4. Đo thời gian bằng timeit

Dữ liệu: `codes = [f"SPX{i:06d}" for i in range(n)]`, tức n mã **không trùng** (trường hợp xấu nhất, phải xét hết lô). Mỗi ô là thời gian **nhỏ nhất** của `timeit.repeat(..., repeat=5)`, quy về một lần gọi.

```python
t1 = min(timeit.repeat(lambda: has_duplicate_v1(codes), number=1, repeat=5))
t2 = min(timeit.repeat(lambda: has_duplicate_v2(codes), number=10, repeat=5)) / 10
```

| n | Giải pháp 1 (giây) | Giải pháp 2 (giây) | GP1 / GP2 |
|---|---|---|---|
| 1.000 | 0,0287 | 0,000087 | ~330 lần |
| 2.000 | 0,1160 | 0,000179 | ~650 lần |
| 4.000 | 0,4591 | 0,000365 | ~1.260 lần |

Nhận xét: khi n tăng gấp đôi, GP1 tăng **~4 lần** (0,029 → 0,116 → 0,459), đúng với O(n²); GP2 tăng **~2 lần** (chỉ nhỉnh hơn một chút), đúng với O(n log n). Ngoại suy GP1 cho 100.000 mã: 0,459 × (100.000 / 4.000)² ≈ **287 giây**, vượt xa giới hạn 3 giây. Đo trực tiếp `print_check_message` (dùng GP2) với 100.000 mã: **0,0116 giây**.

Phiên bản Python và máy đo: **Python 3.13.18**, Linux, CPU Intel Xeon @ 2.30GHz (2 nhân), máy ảo đám mây. Số đo sẽ khác trên máy khác nhưng tỉ lệ tăng khi gấp đôi n vẫn như trên.

## 5. So sánh

| Tiêu chí | Giải pháp 1 (so từng cặp) | Giải pháp 2 (sắp xếp bản sao) |
|---|---|---|
| Thời gian (Big-O) | O(n²): xấu nhất n(n−1)/2 cặp; 100.000 mã ≈ 5 tỉ cặp | O(n log n): chuẩn hóa O(n) + sắp xếp O(n log n) + duyệt O(n) |
| Bộ nhớ phụ (Big-O) | **O(1)**: chỉ vài biến, không tạo list | O(n): list bản sao n mã đã chuẩn hóa |
| Kết quả đo | 0,029 / 0,116 / 0,459 giây (n = 1k/2k/4k), ước tính ~287 giây cho 100k | 0,00009 / 0,00018 / 0,00037 giây; 100k: ~0,012 giây |
| Dễ đọc, dễ bảo trì | Rất dễ: đúng định nghĩa "có hai mã bằng nhau"; hai vòng lặp lồng nhau | Dễ: một dòng `sorted`, một vòng lặp; cần hiểu "sau khi sắp xếp, mã trùng đứng cạnh nhau" và nhớ dùng `sorted` (không phải `.sort()`) |
| Phù hợp với bối cảnh | Chỉ hợp với lô nhỏ (vài nghìn mã); **không đạt** yêu cầu 3 giây cho 100.000 mã | **Đạt** yêu cầu 3 giây với dư địa rất lớn; không sửa list gốc; bộ nhớ thêm 100.000 chuỗi (vài MB) là chấp nhận được với máy chủ kho |

**Giải pháp được chọn và lý do:** `print_check_message` dùng **giải pháp 2**.

- Tiêu chí quyết định là **thời gian** với lô 100.000 mã: GP1 là O(n²), số đo tăng 4 lần mỗi khi n gấp đôi, ngoại suy ~287 giây, không đạt 3 giây. GP2 là O(n log n), đo thực tế ~0,012 giây.
- Cái giá của GP2 là **bộ nhớ phụ O(n)**, nhưng với 100.000 mã ngắn chỉ cỡ vài MB. Trong bối cảnh "máy in không được chờ", đổi một ít bộ nhớ lấy tốc độ là hợp lý.
- GP2 vẫn tôn trọng bẫy 3 vì sắp xếp **bản sao**, list `codes` dùng để in vẫn giữ nguyên thứ tự và cách viết.
- GP1 vẫn được giữ làm `has_duplicate_v1` để đối chiếu: nó đúng theo định nghĩa nên dùng để kiểm tra chéo kết quả của GP2 (mục "hai giải pháp cho cùng kết quả" trong `kiem_tra.py`).

## 6. Chạy tay

Lô bẫy 2: `codes = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]` (các mã đã ở dạng chuẩn, nên chuẩn hóa không đổi gì).

**Giải pháp 1**

| Bước | Trạng thái | So sánh | Kết quả |
|---|---|---|---|
| 1 | i = 0, `hien_tai = "SPX0009"`; j = 1 | `"SPX0009" == "SPX0001"` (lần 1) | khác, sang j tiếp |
| 2 | i = 0; j = 2 | `"SPX0009" == "SPX0002"` (lần 2) | khác, sang j tiếp |
| 3 | i = 0; j = 3 | `"SPX0009" == "SPX0009"` (lần 3) | **bằng** → `return True` |

**Giải pháp 2**

| Bước | Trạng thái | So sánh | Kết quả |
|---|---|---|---|
| 1 | Chuẩn hóa thành list mới `["SPX0009", "SPX0001", "SPX0002", "SPX0009"]` | — | `codes` gốc không đổi |
| 2 | `sorted(...)` → `["SPX0001", "SPX0002", "SPX0009", "SPX0009"]` | 8 phép so sánh `<` bên trong Timsort (đếm bằng cách ghi log trên Python 3.13) | hai `SPX0009` giờ đứng cạnh nhau |
| 3 | k = 0 | `"SPX0001" == "SPX0002"` (lần 1) | khác |
| 4 | k = 1 | `"SPX0002" == "SPX0009"` (lần 2) | khác |
| 5 | k = 2 | `"SPX0009" == "SPX0009"` (lần 3) | **bằng** → `return True` |

Số lần so sánh hai mã: **giải pháp 1: 3 lần**; **giải pháp 2: 3 lần so liền kề + 8 lần so sánh khi sắp xếp = 11 lần**.

Với lô rất nhỏ này GP2 so nhiều hơn vì phải trả chi phí sắp xếp, và GP1 gặp may (mã trùng nằm ngay ở hàng i = 0). Lợi thế của GP2 chỉ lộ ra khi n lớn và trong trường hợp xấu nhất: với n = 100.000 mã không trùng, GP1 cần ~5 tỉ lần so sánh, còn GP2 chỉ cỡ n·log₂n ≈ 1,7 triệu lần.
