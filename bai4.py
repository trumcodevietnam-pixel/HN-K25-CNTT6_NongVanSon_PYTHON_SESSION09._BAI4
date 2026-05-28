
# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# - Phân tích Input/Output:
#   + Input: Lựa chọn menu chính/con (str); Mã đơn hàng, trạng thái (str); 
#            Vị trí chỉnh sửa/xóa (str).
#   + Output: Menu hệ thống, thông báo trạng thái, danh sách đơn hàng có STT, 
#             bảng thống kê số lượng 4 trạng thái và tổng số đơn.
# - Đề xuất giải pháp:
#   + Dùng `match-case` lồng nhau trong `while True` để điều hướng menu 2 cấp.
#   + Dùng `.strip().upper()` để chuẩn hóa dữ liệu đầu vào (Xử lý Bẫy 1).
#   + Dùng `.isdigit()` kiểm tra chuỗi số nguyên dương trước khi ép kiểu `int()`, 
#     kết hợp điều kiện `1 <= vị_trí <= len()` để bắt lỗi dữ liệu (Xử lý Bẫy 2, 3).
#   + Dùng `.split(" - ")` bóc tách trạng thái từ chuỗi để đếm số lượng (Xử lý Bẫy 5).
# - Thiết kế thuật toán (Luồng chương trình):
#   Vòng lặp Menu chính -> Chọn 1: Duyệt & in list -> Chọn 2: Vào Menu con cập nhật 
#   (Thêm: append | Sửa/Xóa: Kiểm tra `.isdigit()` & hợp lệ index -> Gán/Pop) 
#   -> Chọn 3: Tách chuỗi, đếm trạng thái -> Chọn 4: Break thoát chương trình.




order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print('''
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
''')
    choice = input("Nhập lựa chọn: ").strip()
    
    match choice:
        case '1':
            if not order_list:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i, order in enumerate(order_list, start=1):
                    print(f"{i}. {order}")
                    
        case '2':
            while True:
                print('''
                ----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
                1. Thêm đơn hàng mới
                2. Sửa đơn hàng theo vị trí
                3. Xóa đơn hàng theo vị trí
                4. Quay lại menu chính''')
                
                sub_choice = input("Nhập lựa chọn: ").strip()
                
                match sub_choice:
                    case '1':
                        id_order = input("Nhập mã đơn hàng mới: ").upper().strip()
                        status = input("Nhập trạng thái: ").upper().strip()
                        new_order = f"{id_order} - {status}"
                        order_list.append(new_order)
                        print(f"Đã thêm đơn hàng mới thành công!")
                        
                    case '2':
                        pos_input = input("Nhập vị trí đơn hàng cần sửa: ").strip()
                        
                        if pos_input.isdigit():
                            position = int(pos_input)
                            if 1 <= position <= len(order_list):
                                new_id = input("Nhập mã đơn hàng mới: ").upper().strip()
                                new_status = input("Nhập trạng thái mới: ").upper().strip()
                                order_list[position - 1] = f"{new_id} - {new_status}"
                                print("Cập nhật thông tin đơn hàng thành công!")
                            else:
                                print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            print("Vị trí không hợp lệ!")
                            
                    case '3':
                        pos_input = input("Nhập vị trí đơn hàng cần xóa: ").strip()
                        if pos_input.isdigit():
                            position = int(pos_input)
                            if 1 <= position <= len(order_list):
                                removed_order = order_list.pop(position - 1)
                                print(f"Đã xóa thành công đơn hàng: {removed_order}")
                            else:
                                print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            print("Vị trí không hợp lệ!")
                            
                    case '4':
                        break
                        
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                        
        case '3':
            # Chức năng 3: Thống kê đơn hàng theo trạng thái
            count_pending = 0
            count_delivering = 0
            count_completed = 0
            count_cancelled = 0
            
            for item in order_list:
                parts = item.split(" - ")
                if len(parts) == 2:
                    status = parts[1].strip()
                    match status:
                        case "PENDING": count_pending += 1
                        case "DELIVERING": count_delivering += 1
                        case "COMPLETED": count_completed += 1
                        case "CANCELLED": count_cancelled += 1
            
            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING: {count_pending}")
            print(f"DELIVERING: {count_delivering}")
            print(f"COMPLETED: {count_completed}")
            print(f"CANCELLED: {count_cancelled}")
            print(f"Tổng số đơn hàng: {len(order_list)}")
            
        case '4':
            print("Thoát chương trình.")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")