# Khởi tạo các biến toàn cục để lưu trữ dữ liệu đơn hàng dùng chung giữa các chức năng
sender_name_after = ""
sender_phone_after = ""
pickup_address_after = ""
receiver_name_after = ""
receiver_phone_after = ""
delivery_address_after = ""
delivery_note_after = ""

while True:
    print("+=============================================================+")
    print("|   HỆ THỐNG QUẢN LÝ VÀ CHUẨN HÓA ĐƠN GIAO HÀNG GRABEXPRESS   |")
    print("+=============================================================+")
    print("|  1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê           |")
    print("|  2. Chuẩn hóa mã đơn hàng                                   |")
    print("|  3. Ẩn số điện thoại khách hàng                             |")
    print("|  4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng    |")
    print("|  5. Thoát chương trình                                      |")
    print("+=============================================================+")
    choice = input("> Mời bạn chọn chức năng (1-5): ")

    match choice:
        case "1":
            print()
            # Bẫy 1: Các trường dữ liệu rỗng (Áp dụng vòng lặp while cho từng trường)
            while True:
                sender_name = input("- Tên người gửi: ")
                if sender_name.strip() == "":
                    print("  [!] Tên người gửi không được bỏ trống. Vui lòng nhập lại!")
                else:
                    break
                    
            while True:
                sender_phone = input("- Số điện thoại người gửi: ")
                if sender_phone.strip() == "":
                    print("  [!] Số điện thoại người gửi không được bỏ trống. Vui lòng nhập lại!")
                else:
                    break

            while True:
                pickup_address = input("- Địa chỉ lấy hàng: ")
                if pickup_address.strip() == "":
                    print("  [!] Địa chỉ lấy hàng không được bỏ trống. Vui lòng nhập lại!")
                else:
                    break
                    
            while True:
                receiver_name = input("- Tên người nhận: ")
                if receiver_name.strip() == "":
                    print("  [!] Tên người nhận không được bỏ trống. Vui lòng nhập lại!")
                else:
                    break
                    
            while True:
                receiver_phone = input("- Số điện thoại người nhận: ")
                if receiver_phone.strip() == "":
                    print("  [!] Số điện thoại người nhận không được bỏ trống. Vui lòng nhập lại!")
                else:
                    break

            while True:
                delivery_address = input("- Địa chỉ giao hàng: ")
                if delivery_address.strip() == "":
                    print("  [!] Địa chỉ giao hàng không được bỏ trống. Vui lòng nhập lại!")
                else:
                    break

            while True:
                delivery_note = input("- Ghi chú giao hàng: ")
                if delivery_note.strip() == "":
                    print("  [!] Ghi chú giao hàng không được bỏ trống. Vui lòng nhập lại!")
                else:
                    break

            # Lưu lại dữ liệu thô để dùng cho chức năng 3
            sender_phone_after = sender_phone.strip()
            receiver_phone_after = receiver_phone.strip()

            print("\n--- KẾT QUẢ XỬ LÝ ĐƠN HÀNG ---")
            print("- Tên người gửi sau khi loại bỏ khoảng trắng và viết hoa chữ cái đầu:")
            sender_name_after = sender_name.strip().title()
            print(sender_name_after)

            print("\n- Tên người nhận sau khi loại bỏ khoảng trắng và viết hoa chữ cái đầu:")
            receiver_name_after = receiver_name.strip().title()
            print(receiver_name_after)

            print("\n- Địa chỉ lấy hàng sau khi chuẩn hóa khoảng trắng:")
            # Dùng split() và join() để xóa sạch các khoảng trắng dư thừa ở giữa các từ
            pickup_address_after = " ".join(pickup_address.split())
            print(pickup_address_after)

            print("\n- Địa chỉ giao hàng sau khi chuẩn hóa khoảng trắng:")
            delivery_address_after = " ".join(delivery_address.split())
            print(delivery_address_after)

            print("\n- Ghi chú giao hàng sau khi loại bỏ khoảng trắng đầu và cuối:")
            delivery_note_after = delivery_note.strip()
            print(delivery_note_after)

            print("\n- Độ dài ghi chú giao hàng:")
            note_len = len(delivery_note_after)
            print(note_len)

            print("\n- Số lượng từ trong ghi chú giao hàng:")
            note_word_count = len(delivery_note_after.split())
            print(note_word_count)

            print("\n- Ghi chú giao hàng dạng chữ thường:")
            print(delivery_note_after.lower())

            print("\n- Ghi chú giao hàng dạng chữ hoa:")
            print(delivery_note_after.upper())
            print()

        case "2":
            print()
            order_id = input("- Nhập mã đơn hàng cần chuẩn hóa: ")
            
            if order_id.strip() == "":
                print("Mã đơn hàng không được bỏ trống!")
            else:
                print("\n- Mã đơn hàng ban đầu:")
                print(order_id)
                
                print("- Mã đơn hàng sau khi được chuẩn hóa:")
                # Xóa khoảng trắng 2 đầu, viết hoa, thay khoảng trắng ở giữa bằng dấu gạch ngang
                order_id_clean = "-".join(order_id.strip().upper().split())
                
                # Kiểm tra tiền tố GRAB-
                if order_id_clean[:5] != "GRAB-":
                    order_id_clean = "GRAB-" + order_id_clean
                    
                print(order_id_clean)
            print()

        case "3":
            print()
            if sender_phone_after == "" or receiver_phone_after == "":
                print("Vui lòng chạy chức năng 1 để nhập thông tin đơn hàng trước!")
            else:
                print("--- ẨN SỐ ĐIỆN THOẠI KHÁCH HÀNG ---")
                
                # Xử lý SĐT Người Gửi
                check_digit_sender = sender_phone_after.isdigit()
                check_length_sender = (len(sender_phone_after) == 10)
                
                # Bẫy 2 & Bẫy 3: Đánh giá dựa trên cờ
                if not check_digit_sender:
                    print("SĐT người gửi: Số điện thoại không hợp lệ (chứa ký tự không phải chữ số)")
                elif not check_length_sender:
                    print("SĐT người gửi: Số điện thoại không hợp lệ (phải có đúng 10 ký tự)")
                else:
                    # Hợp lệ: Lấy 3 số đầu + ***** + 2 số cuối
                    masked_sender = sender_phone_after[:3] + "*****" + sender_phone_after[-2:]
                    print(f"SĐT người gửi: {masked_sender}")

                # Xử lý SĐT Người Nhận
                check_digit_receiver = receiver_phone_after.isdigit()
                check_length_receiver = (len(receiver_phone_after) == 10)
                
                if not check_digit_receiver:
                    print("SĐT người nhận: Số điện thoại không hợp lệ (chứa ký tự không phải chữ số)")
                elif not check_length_receiver:
                    print("SĐT người nhận: Số điện thoại không hợp lệ (phải có đúng 10 ký tự)")
                else:
                    masked_receiver = receiver_phone_after[:3] + "*****" + receiver_phone_after[-2:]
                    print(f"SĐT người nhận: {masked_receiver}")
            print()

        case "4":
            print()
            # Bẫy 4: Chưa nhập ghi chú nhưng chọn chức năng tìm kiếm
            if delivery_note_after == "":
                print("Chưa có ghi chú giao hàng để tìm kiếm. Vui lòng chạy chức năng 1 trước!")
            else:
                search_word = input("> Từ khóa cần tìm: ")
                replace_word = input("> Từ khóa thay thế: ")
                
                word_count = delivery_note_after.count(search_word)
                
                if word_count > 0:
                    note_replaced = delivery_note_after.replace(search_word, replace_word)
                    print(f"\nSố lần xuất hiện của từ khóa: {word_count}")
                    print("Ghi chú đơn hàng sau khi thay thế:")
                    print(note_replaced)
                    
                    # Cập nhật lại giá trị ghi chú nếu muốn thay thế lưu lại cho lần tra cứu sau
                    delivery_note_after = note_replaced
                else:
                    print(f"Không tìm thấy từ khóa '{search_word}' trong ghi chú giao hàng!")
            print()

        case "5":
            print()
            print("Thoát chương trình")
            print()
            break

        case _:
            # Bẫy 5 & Bẫy 6: Bắt tất cả lỗi nhập ngoài phạm vi, chữ cái, số thập phân, ký tự đặc biệt
            print()
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            print()