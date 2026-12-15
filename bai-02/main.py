"""Chương trình menu dòng lệnh danh sách Xem tiếp FPT Play. Chạy: python main.py"""
from xem_tiep import make_list, watch, finish, next_show, check_title


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT PLAY - XEM TIẾP =====")
    print("1. Xem danh sách")
    print("2. Mở một chương trình")
    print("3. Xem tiếp")
    print("4. Đánh dấu đã xem xong")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shows = make_list()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        try:
            if choice == "1":
                print(shows.to_text())
                print("Có " + str(shows.count()) + " chương trình")
            elif choice == "2":
                title = input("Tên chương trình: ")
                title = check_title(title)
                removed = watch(shows, title)
                print("Đang xem: " + title + ".")
                if removed is not None:
                    print("Đã bỏ chương trình cũ nhất: " + removed + ".")
            elif choice == "3":
                title = next_show(shows)
                if title is None:
                    print("Danh sách xem tiếp đang rỗng.")
                else:
                    print("Tiếp tục xem: " + title)
            elif choice == "4":
                title = input("Tên chương trình: ")
                finished_title = finish(shows, title)
                print("Đã xem xong " + finished_title + ".")
            elif choice == "5":
                print("Hẹn gặp lại trên FPT Play!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi: " + str(error))


if __name__ == "__main__":
    main()
