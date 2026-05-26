video_account = ""
video_title = ""
video_description = ""
video_hashtags = ""

while True:
    print("""
+===============================================+
|       HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK        |
+===============================================+
| 1. Nhập và phân tích thông tin video          |
| 2. Chuẩn hóa tên tài khoản                    |
| 3. Kiểm tra tính hợp lệ của hashtag           |
| 4. Tim kiếm và thay thế từ khóa trong mô tả   |
| 5. Thoát chương trình                         |
+===============================================+""")
    try:
        choice = int(input("> Mời bạn chọn chức năng (1-5): "))
        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ")
            continue
        if choice == 1:
            video_account = input("Nhập tên tài khoản người đăng video: ").strip()
            if video_account.strip() == "":
                print("Tên tài khoản không được rỗng")
                continue
            video_title = input("Nhập tiêu đề video: ")
            video_description = input("Nhập mô tả video: ").strip()
            if video_description == "":
                print("Mô tả không được rỗng")
                continue
            video_hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ").strip()
            title = video_title.strip().title()
            hashtag_list = video_hashtags.split(",")
            print("\n===== BÁO CÁO THỐNG KÊ =====")
            print("Tên tài khoản:", video_account)
            print("Tiêu đề:", title)
            print("Mô tả:", video_description)
            print(f"Độ dài mô tả video: {len(video_description)} ký tự")
            print(f"Số lượng từ trong mô tả video: {len(video_description.split())} từ")
            print("Danh sách hashtag:", video_hashtags)
            print("Số lượng hashtag:", len(hashtag_list))
            print("Mô tả chữ thường:", video_description.lower())
            print("Mô tả chữ hoa:", video_description.upper())
        elif choice == 2:
            print("\n===== CHUẨN HÓA TÀI KHOẢN =====")
            account_input = input("Nhập tên tài khoản TikTok: ").strip()
            if account_input == "":
                print("Tên tài khoản không được rỗng")
                continue
            account = "@" + account_input.lower()
            print(f"Tài khoản ban đầu: {account_input}")
            print(f"Tài khoản chuẩn hóa: {account}")
        elif choice == 3:
            print("\n===== KIỂM TRA HASHTAG =====")
            hashtag = input("Nhập hashtag: ").strip()
            if hashtag == "":
                print("Hashtag không được rỗng")
            elif hashtag[0] != "#":
                print("Hashtag phải bắt đầu bằng ký tự #")
            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")
            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")
            else:
                valid = True
                content = hashtag[1:]
                for char in content:
                    if not (char.isalpha() or char.isdigit() or char == "_"):
                        valid = False
                if valid == True:
                    print("Hashtag hợp lệ")
                    if video_hashtags == "":
                        video_hashtags = hashtag
                    else:
                        video_hashtags += "," + hashtag
                    print(f"Danh sách hashtag hiện tại: {video_hashtags}")
                else:
                    print("Hashtag chỉ được chứa chữ cái, số hoặc dấu gạch dưới")
        elif choice == 4:
            print("\n===== TÌM KIẾM VÀ THAY THẾ =====")
            if video_description == "":
                print("Chưa có mô tả video để xử lý")
                continue
            search_word = input("Nhập từ khóa cần tìm: ").strip()
            replace_word = input("Nhập từ khóa thay thế: ").strip()
            if search_word in video_description:
                count_word = video_description.count(search_word)
                new_description = video_description.replace(search_word, replace_word)
                print("\nMô tả sau khi thay thế:")
                print(new_description)
                print(f"Số lần từ khóa xuất hiện: {count_word}")
            else:
                print("Không tìm thấy từ khóa trong mô tả")
        elif choice == 5:
            print("Thoát chương trình")
            break
        else:
            print("Lựa chọn không hợp lệ")
    except:
        print("Lựa chọn không hợp lệ")
        continue
