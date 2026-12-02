"""Chương trình menu dòng lệnh tách chuỗi tìm kiếm Điện Máy Xanh. Chạy: python main.py"""
from tach_tu_khoa import make_keywords, normalize, count_fast, best_split, add_keyword, benchmark

REPEATS = (6, 8, 10)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - TÁCH CHUỖI TÌM KIẾM =====")
    print("1. Tách chuỗi tìm kiếm")
    print("2. Thêm từ khóa")
    print("3. Xem từ điển")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    keywords = make_keywords()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            text_in = input("Chuỗi tìm kiếm: ")
            try:
                text = normalize(text_in)
                count = count_fast(text, keywords)
                if count == 0:
                    print("Không tách được: có đoạn chưa có trong từ điển.")
                else:
                    words = best_split(text, keywords)
                    print(f"Có {count} cách tách. Gợi ý: {' '.join(words)}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "2":
            word_in = input("Từ khóa mới: ")
            try:
                added = add_keyword(keywords, word_in)
                print(f"Đã thêm {added}. Từ điển có {len(keywords)} từ.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            print(", ".join(sorted(keywords)))

        elif choice == "4":
            rows = benchmark(REPEATS)
            print("số lần lặp | bản cũ (ms) | bản mới (ms)")
            for k, old_ms, new_ms in rows:
                print(f"{k} | {old_ms:.1f} | {new_ms:.2f}")

        elif choice == "5":
            print("Đã lưu từ điển. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()