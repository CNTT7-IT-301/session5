"""Nghiệp vụ tách chuỗi tìm kiếm viết liền không dấu thành từ khóa, cho ô tìm kiếm của Điện Máy Xanh.

Khách hay gõ liền không dấu, ví dụ "tainghebluetooth". Hệ thống tách chuỗi thành dãy từ khóa có trong từ điển
(từ khóa là chuỗi chữ cái thường a-z). Một "cách tách" là một dãy từ khóa ghép lại đúng bằng chuỗi.
"""
import timeit
from functools import lru_cache

SAMPLE_KEYWORDS = ["tai", "nghe", "tainghe", "blue", "tooth", "bluetooth", "sac", "du", "phong", "duphong",
                   "sacduphong", "khong", "day", "khongday", "loa", "may", "tinh", "maytinh"]


def make_keywords():
    """Có sẵn. Trả về bản sao từ điển mẫu."""
    return SAMPLE_KEYWORDS[:]


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng, đổi chữ thường; chuỗi rỗng hoặc có ký tự ngoài a-z báo ValueError."""
    text = "".join(text.split()).lower()
    if not text or not all("a" <= ch <= "z" for ch in text):
        raise ValueError("Chuỗi chỉ được gồm chữ cái a-z không dấu")
    return text


def count_slow(text, keywords):
    """Có sẵn. Bản cũ đang chạy, KHÔNG sửa. Số cách tách text thành dãy từ khóa trong keywords."""
    if text == "":
        return 1
    total = 0
    for word in keywords:
        if text.startswith(word):
            total += count_slow(text[len(word):], keywords)
    return total


def count_fast(text, keywords):
    """Cùng kết quả với count_slow; chuỗi 300 ký tự trong 1 giây. Không gọi count_slow, không làm đổi keywords."""
    n = len(text)
    ways = [0] * (n + 1)
    ways[0] = 1

    # ways[i] là số cách tách từ đầu chuỗi đến vị trí i
    for i in range(n):
        if ways[i] == 0:
            continue
        for word in keywords:
            if word and text.startswith(word, i):
                ways[i + len(word)] += ways[i]
    return ways[n]


def best_split(text, keywords):
    """Cách tách ít từ khóa nhất (list từ khóa); nhiều cách cùng số từ thì lấy cách nhỏ nhất khi so sánh hai list
    (so từng từ theo thứ tự chữ cái); không tách được trả None. Chuỗi 300 ký tự trong 1 giây."""
    n = len(text)
    best = [None] * (n + 1)
    best[n] = []

    # Tính ngược từ cuối chuỗi về đầu chuỗi
    for i in range(n - 1, -1, -1):
        chosen = None
        for word in keywords:
            if word and text.startswith(word, i):
                rest = best[i + len(word)]
                if rest is not None:
                    option = [word] + rest
                    if chosen is None or (len(option), option) < (len(chosen), chosen):
                        chosen = option
        best[i] = chosen
    return best[0]


def add_keyword(keywords, text):
    """Thêm từ khóa (chữ thường a-z, 2 đến 20 ký tự, chưa có) vào cuối từ điển, trả về từ khóa. Lỗi (từ điển giữ nguyên):
    "Từ khóa phải gồm 2 đến 20 chữ cái a-z", "Từ khóa <từ> đã có"."""
    word = text.strip().lower()
    if len(word) < 2 or len(word) > 20 or not all("a" <= ch <= "z" for ch in word):
        raise ValueError("Từ khóa phải gồm 2 đến 20 chữ cái a-z")
    if word in keywords:
        raise ValueError(f"Từ khóa {word} đã có")
    keywords.append(word)
    return word


def benchmark(repeats, number=1):
    """Với từng k trong repeats, chuỗi là "sacduphong" lặp k lần, từ điển mẫu: đo bằng timeit một lần count_slow và count_fast (ms).
    Trả về list bộ (k, ms bản cũ, ms bản mới)."""
    keywords = make_keywords()
    rows = []
    for k in repeats:
        text = "sacduphong" * k
        old_ms = timeit.timeit(lambda: count_slow(text, keywords), number=number) * 1000 / number
        new_ms = timeit.timeit(lambda: count_fast(text, keywords), number=number) * 1000 / number
        rows.append((k, old_ms, new_ms))
    return rows