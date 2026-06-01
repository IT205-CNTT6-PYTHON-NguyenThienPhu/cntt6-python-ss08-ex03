# 1.phân tích và thiết kế giải pháp:
# - input: nhận các biến dạng chuỗi như tên shop, sản phẩm, mô tả, danh mục, từ khóa và lựa chọn menu.
# - output: in ra dữ liệu chuẩn hóa, đếm số lượng, mã giảm giá và mô tả sau khi thay thế.
# - xử lý:
#   + dùng while true bọc bên ngoài menu để lặp liên tục.
#   + dùng match-case với biến choice (chuỗi) để tự động bắt bẫy 3 và 4 tại case _.
#   + chức năng 1: dùng while để bắt buộc nhập lại nếu tên shop hoặc mô tả bị rỗng (bẫy 1, 2). dùng strip(), title(), lower(), upper(), split(), len() để định dạng và đếm số lượng.
#   + chức năng 2: chuẩn hóa bằng strip(), lower() và replace(" ", "-"). dùng if (not shop_name.startswith("shop-")) để nối thêm tiền tố nếu chưa có.
#   + chức năng 3: dùng if-elif với các hàm len(), isupper(), isalnum(), startswith() để bắt lỗi từng trường hợp. nếu hợp lệ thì nối thêm vào chuỗi danh sách mã giảm giá.
#   + chức năng 4: dùng count() tìm từ khóa, nếu đếm lớn hơn 0 thì dùng replace() thay thế, gán lại biến và in ra.


# 2. triển khai code
shop_name = ""
description = ""
list_discount = ""

while True:
    print("------Hệ thống quản lý nội dung Shopee------")
    print("1. Nhập và phân tích thông tin sản phẩm")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra tính hợp lệ của mã giảm giá")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình!")
    print("----------------------------------------------")
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            shop_name = input("Nhập tên shop:")
            while (shop_name.strip() == ""):
                print("Tên shop không được bỏ trống")
                shop_name = input("Nhập tên shop:")
            product_name = input("Nhập vào tên sản phẩm: ")
            description = input("Nhập vào mô tả:")
            while (description.strip() == ""):
                print("Mô tả sản phẩm không được rỗng")
                description = input("Nhập vào mô tả:")
            category = input("Nhập vào danh mục sản phẩm: ")
            list_keyword = input("Nhập vào danh sách từ khóa: ")
            print(f"tên shop: {shop_name.strip()}")
            print(f"tên sản phẩm: {product_name.title().strip()}")
            print(f"Mô tả: {description.strip()}")
            print(f"Độ dài mô tả sản phẩm: {len(description)}")
            print(f"Danh mục sản phẩm: {category.strip().lower()}")
            temp_list = list_keyword.split(",")
            print(f"Danh sách từ khóa sau khi chuẩn hóa khoảng trắng: {list_keyword.strip()}")
            print(f"Số lượng từ khóa tìm kiếm: {len(temp_list)}")
            print(f"Mô tả sản phẩm chuyển thành chữ thường: {description.lower()}")
            print(f"Mô tả sản phẩm chuyển thành chữ hoa: {description.upper()}")
        case "2":
            print(f"Tên shop ban đầu: {shop_name}")
            new_shop_name = shop_name.strip().lower().replace(" ", "-")
            if (not new_shop_name.startswith("shop-")):
                new_shop_name = "shop-" + new_shop_name
            print(f"Tên shop được chuẩn hóa: {new_shop_name}")
        case "3":
            new_discount = input("Nhập vào mã giảm giá mới: ")
            if (new_discount == ""):
                print("Không được rỗng!")
            elif (" " in new_discount):
                print("Không được chứa khoảng trắng")
            elif (len(new_discount) < 6 or len(new_discount) > 12):
                print("Mã giảm giá phải có độ dài từ 6 đến 12 kí tự")
            elif (not new_discount.isupper()):
                print("Phải được viết hoa toàn bộ")
            elif (not new_discount.isalnum()):
                print("Chỉ được chứa chữ cái và chữ số")
            elif (not new_discount.startswith("SALE")):
                print("Phải bắt đầu bằng chuỗi SALE")
            else:
                print("Mã giảm giá hợp lệ!")
                if (list_discount == ""):
                    list_discount = new_discount
                else:
                    list_discount = list_discount + ", " + new_discount
                print(f"danh sách mã giảm giá mới: {list_discount}")
        case "4":
            find_word = input("Nhập vào từ khóa cần tìm: ")
            replace_word = input("Nhập vào từ khóa cần thay thế: ")
            count_word = description.count(find_word)
            if (count_word > 0):
                description = description.replace(find_word, replace_word)
                print(f"Mô tả sau khi thay thế:\n{description}")
                print(f"Số lượng từ tìm được là: {count_word}")
            else:
                print("Không tìm thấy từ khóa phù hợp")
        case "5":
            print("Đã thoát chương trình!!!")
            break
        case _:
            print("Lựa chọn không hợp lệ!!! Vui lòng nhập lại")