# Phân tích và thiết kế: tách chuỗi tìm kiếm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tách chuỗi tìm kiếm | Chuỗi tìm kiếm (str) | Có <k> cách tách. Gợi ý: <từ> <từ> ... | Không tách được: có đoạn chưa có trong từ điển. / Lỗi: Chuỗi chỉ được gồm chữ cái a-z không dấu |
| 2. Thêm từ khóa | Từ khóa mới (str) | Đã thêm <từ>. Từ điển có <số lượng> từ. | Lỗi: Từ khóa phải gồm 2 đến 20 chữ cái a-z / Lỗi: Từ khóa <từ> đã có |
| 3. Xem từ điển | Không có | Danh sách từ khóa xếp theo chữ cái, cách nhau bởi ", " | Không có |
| 4. Đo bản cũ và bản mới | Không có | Bảng gồm 3 cột: số lần lặp, bản cũ (ms), bản mới (ms) với k = 6, 8, 10 | Không có |
| 5. Thoát | Không có | Đã lưu từ điển. Tạm biệt! | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Phân tích count_slow

Cây lời gọi count_slow("sacduphong", ...):

    count_slow("sacduphong")
    |-- "sac" -> count_slow("duphong")
    |   |-- "du" -> count_slow("phong")
    |   |   |-- "phong" -> count_slow("") -> 1
    |   |-- "duphong" -> count_slow("") -> 1
    |-- "sacduphong" -> count_slow("") -> 1

Mỗi khối "sacduphong" có 3 cách tách nên gọi xuống phần chuỗi còn lại 3 lần. Các lời gọi bị lặp lại là toàn bộ các hậu tố bắt đầu từ mỗi khối "sacduphong" phía sau và chuỗi rỗng "". Độ phức tạp thời gian là O(3^k).

| Số lần lặp k | Số lời gọi bản cũ |
|---|---|
| 1 | 6 |
| 2 | 21 |
| k | (5 * 3^k - 3) / 2 |

## 3. Thiết kế count_fast, best_split và số đo

- count_fast: dùng quy hoạch động với mảng ways kích thước n + 1 (ways[0] = 1). Duyệt i từ 0 đến n - 1, nếu ways[i] > 0 thì kiểm tra từng từ khóa khớp tại vị trí i và cộng ways[i] vào ways[i + len(word)]. Mỗi vị trí chỉ tính đúng 1 lần. Big-O: thời gian O(n * m), bộ nhớ O(n).
- best_split: dùng quy hoạch động từ phải sang trái với mảng best kích thước n + 1 (best[n] = []). Tại mỗi vị trí i, ghép [word] + best[i + len(word)] và chọn phương án nhỏ nhất theo cặp (số từ, danh sách từ). Mỗi vị trí chỉ tính đúng 1 lần. Big-O: thời gian O(n^2 * m), bộ nhớ O(n^2).

Phiên bản Python, máy đo: Python 3.11, Windows 11

| Số lần lặp | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 6 | 1.9 | 0.06 |
| 8 | 15.6 | 0.07 |
| 10 | 143.4 | 0.08 |

## Nghiên cứu mở rộng

lru_cache: cache_info, maxsize, hashable:
- lru_cache lưu kết quả các lần gọi hàm vào bộ nhớ đệm (dạng bảng băm) để tái sử dụng khi gặp lại cùng bộ tham số.
- cache_info() trả về CacheInfo(hits, misses, maxsize, currsize), trong đó hits là số lần lấy từ cache, misses là số lần phải tính mới, currsize là số mục đang lưu.
- maxsize là số lượng kết quả tối đa được lưu (mặc định 128). maxsize=None lưu không giới hạn; maxsize quá nhỏ (như maxsize=2) khiến kết quả cũ bị đẩy ra liên tục theo cơ chế LRU nên phải tính lại nhiều lần.
- Tham số phải hashable (như str, int, tuple) vì lru_cache dùng tham số làm khóa trong dictionary nội bộ. Truyền list sẽ gây lỗi TypeError: unhashable type: 'list'.
- Bộ nhớ của cache tăng theo currsize và kích thước dữ liệu lưu trữ, cần chọn maxsize phù hợp hoặc gọi cache_clear() để tránh tốn RAM.

Kết quả nghien_cuu.py:
- Khi truyền list từ khóa vào hàm có @lru_cache: báo lỗi TypeError: unhashable type: 'list'. Sửa bằng cách chuyển list sang tuple trước khi truyền.
- Với "sacduphong" * 10 và maxsize=None: thời gian ~0.04 ms, CacheInfo(hits=20, misses=31, maxsize=None, currsize=31).
- Với "sacduphong" * 10 và maxsize=2: thời gian ~85 ms (chậm gần bằng bản cũ do cache quá nhỏ, misses tăng mạnh).

Nguồn đã đọc:

1. https://docs.python.org/3/library/functools.html#functools.lru_cache
2. https://docs.python.org/3/glossary.html#term-hashable
