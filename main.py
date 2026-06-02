# 1.phân tích và thiết kế giải pháp:
# - input: tên người gửi, sđt gửi, địa chỉ lấy, tên nhận, sđt nhận, địa chỉ giao, ghi chú, mã đơn hàng, từ khóa.
# - output: dữ liệu chuẩn hóa, số điện thoại ẩn, mã đơn mới, ghi chú sau thay thế.
# - xử lý:
#   + dùng while true bọc menu chính.
#   + dùng match-case với biến choice dạng chuỗi để tự động bắt bẫy 5 và 6 tại case _.
#   + chức năng 1: dùng while kết hợp biến.strip() == "" để bắt buộc nhập đủ các trường (bẫy 1). in các thông tin bằng f-string kết hợp strip(), title(), lower(), upper(), split(), len().
#   + chức năng 2: nhập mã đơn hàng. dùng strip().upper().replace(" ", "-"). dùng if not startswith("GRAB-") để thêm tiền tố.
#   + chức năng 3: kiểm tra sđt người gửi và người nhận. dùng not isdigit() để check bẫy 2 (chứa chữ), len() != 10 để check bẫy 3. nếu hợp lệ, dùng slicing [:3] lấy 3 số đầu, [-2:] lấy 2 số cuối và nối chuỗi "*****" ở giữa.
#   + chức năng 4: kiểm tra nếu note rỗng thì in thông báo bẫy 4. dùng count() tìm từ khóa, nếu > 0 thì replace() và in ra, ngược lại báo không tìm thấy.
#   + chức năng 5: in thông báo và break để thoát.

# 2.Code
sender_name = ""
sender_phone = ""
pickup_address = ""
receiver_name = ""
receiver_phone = ""
delivery_address = ""
note = ""

while True:
    print("------Hệ Thống Quản Lý Đơn Hàng Grab Express------")
    print("1. Nhập và phân tích thông tin đơn hàng")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú")
    print("5. Thoát chương trình!")
    print("--------------------------------------------------")
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            sender_name = input("Nhập tên người gửi:")
            while (sender_name.strip() == ""):
                print("Tên người gửi không được bỏ trống")
                sender_name = input("Nhập tên người gửi:")
            
            sender_phone = input("Nhập số điện thoại người gửi:")
            while (sender_phone.strip() == ""):
                print("Số điện thoại người gửi không được bỏ trống")
                sender_phone = input("Nhập số điện thoại người gửi:")
                
            pickup_address = input("Nhập địa chỉ lấy hàng:")
            while (pickup_address.strip() == ""):
                print("Địa chỉ lấy hàng không được bỏ trống")
                pickup_address = input("Nhập địa chỉ lấy hàng:")
                
            receiver_name = input("Nhập tên người nhận:")
            while (receiver_name.strip() == ""):
                print("Tên người nhận không được bỏ trống")
                receiver_name = input("Nhập tên người nhận:")
                
            receiver_phone = input("Nhập số điện thoại người nhận:")
            while (receiver_phone.strip() == ""):
                print("Số điện thoại người nhận không được bỏ trống")
                receiver_phone = input("Nhập số điện thoại người nhận:")
                
            delivery_address = input("Nhập địa chỉ giao hàng:")
            while (delivery_address.strip() == ""):
                print("Địa chỉ giao hàng không được bỏ trống")
                delivery_address = input("Nhập địa chỉ giao hàng:")
                
            note = input("Nhập ghi chú giao hàng:")
            while (note.strip() == ""):
                print("Ghi chú giao hàng không được bỏ trống")
                note = input("Nhập ghi chú giao hàng:")
            
            print(f"Tên người gửi: {sender_name.strip().title()}")
            print(f"Tên người nhận: {receiver_name.strip().title()}")
            print(f"Địa chỉ lấy hàng: {pickup_address.strip()}")
            print(f"Địa chỉ giao hàng: {delivery_address.strip()}")
            print(f"Ghi chú giao hàng: {note.strip()}")
            print(f"Độ dài ghi chú giao hàng: {len(note)}")
            temp_list = note.split()
            print(f"Số lượng từ trong ghi chú giao hàng: {len(temp_list)}")
            print(f"Ghi chú giao hàng dạng chữ thường: {note.lower()}")
            print(f"Ghi chú giao hàng dạng chữ hoa: {note.upper()}")
            
        case "2":
            order_code = input("Nhập mã đơn hàng: ")
            print(f"Mã đơn hàng ban đầu: {order_code}")
            new_order_code = order_code.strip().upper().replace(" ", "-")
            if (not new_order_code.startswith("GRAB-")):
                new_order_code = "GRAB-" + new_order_code
            print(f"Mã đơn hàng sau khi được chuẩn hóa: {new_order_code}")
            
        case "3":
            if (not sender_phone.isdigit()):
                print("Số điện thoại người gửi không hợp lệ")
            elif (len(sender_phone) != 10):
                print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            else:
                hidden_sender = sender_phone[:3] + "*****" + sender_phone[-2:]
                print(f"SĐT người gửi: {hidden_sender}")
                
            if (not receiver_phone.isdigit()):
                print("Số điện thoại người nhận không hợp lệ")
            elif (len(receiver_phone) != 10):
                print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            else:
                hidden_receiver = receiver_phone[:3] + "*****" + receiver_phone[-2:]
                print(f"SĐT người nhận: {hidden_receiver}")

        case "4":
            if (note.strip() == ""):
                print("Chưa có ghi chú giao hàng để tìm kiếm")
            else:
                find_word = input("Nhập vào từ khóa cần tìm: ")
                replace_word = input("Nhập vào từ khóa cần thay thế: ")
                count_word = note.count(find_word)
                if (count_word > 0):
                    note = note.replace(find_word, replace_word)
                    print(f"Số lần xuất hiện của từ khóa: {count_word}")
                    print(f"Ghi chú đơn hàng sau khi thay thế:\n{note}")
                else:
                    print("Không tìm thấy từ khóa phù hợp")
                    
        case "5":
            print("Thoát chương trình!!!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ!!! Vui lòng nhập lại")