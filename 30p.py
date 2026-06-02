parking_lot = []
current_id = 1

while True:
    print("\n" + "="*50)
    print("QUẢN LÝ BÃI XE - SMART PARKING".center(50))
    print("="*50)
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Tìm kiếm xe theo mã (id)")
    print("4. Xóa xe khỏi bãi (khi xe ra)")
    print("5. Thoát chương trình")
    print("="*50)

    try:
        user_choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    except ValueError:
        print("[Lỗi]: Vui lòng nhập số nguyên từ 1 đến 5!")
        continue
    # Chức năng 1: Thêm xe mới
    if user_choice == 1:
        print("\n--- THÊM XE MỚI ---")
        
        # Nhập và validate Loại xe (không được trống)
        while True:
            vehicle_type = input("Nhập loại xe (VD: Xe may, O to): ").strip()
            if not vehicle_type:
                print("[Lỗi]: Loại xe không được để trống. Vui lòng nhập lại!")
            else:
                break  
        # Nhập và validate owner không được trống
        while True:
            owner = input("Nhập tên chủ xe: ").strip()
            if not owner:
                print("[Lỗi]: Tên chủ xe không được để trống. Vui lòng nhập lại!")
            else:
                break
        # Lưu dữ liệu vào Dictionary và List
        new_vehicle = {
            'id': current_id,
            'type': vehicle_type,
            'owner': owner
        }
        parking_lot.append(new_vehicle)
        print(f"[Thành công]: Đã thêm xe của {owner} vào hệ thống với ID {current_id}!")
        current_id += 1
    # Chức năng 2: Hiển thị danh sách
    elif user_choice == 2:
        print("\n--- DANH SÁCH XE TRONG BÃI ---")
        if len(parking_lot) == 0:
            print("Bãi xe hiện đang trống!")
        else:
            print(f"{'ID':<5} | {'Loại xe':<15} | {'Chủ xe':<20}")
            print("-" * 45)
            # Duyệt và in thông tin từng xe
            for vehicle in parking_lot:
                print(f"{vehicle['id']:<5} | {vehicle['type']:<15} | {vehicle['owner']:<20}")
    # Chức năng 3: Tìm kiếm xe theo ID
    elif user_choice == 3:
        print("\n--- TÌM KIẾM XE ---")
        try:
            search_id = int(input("Nhập ID xe cần tìm: "))
            found_vehicle = None
            for vehicle in parking_lot:
                if vehicle['id'] == search_id:
                    found_vehicle = vehicle
                    break      
            if found_vehicle:
                print(f"Thông tin chi tiết: {found_vehicle}")
            else:
                print(f"Không tìm thấy xe có ID {search_id}!")
        except ValueError:
            print("[Lỗi]: ID phải là một số nguyên hợp lệ!")
    # Chức năng 4: Xóa xe khỏi bãi
    elif user_choice == 4:
        print("\n--- XÓA XE (CHECK-OUT) ---")
        try:
            delete_id = int(input("Nhập ID xe cần xóa: "))
            found_index = -1
            for i in range(len(parking_lot)):
                if parking_lot[i]['id'] == delete_id:
                    found_index = i
                    break
            if found_index != -1:
                del parking_lot[found_index]
                print(f"Đã xóa xe ID {delete_id} thành công!")
            else:
                print("Không tìm thấy xe để xóa!")
        except ValueError:
            print("[Lỗi]: ID phải là một số nguyên hợp lệ!")
    # Case 5: Thoát 
    elif user_choice == 5:
        print("Xin chào chú em nhé")
        break    
    else:
        print("[Lỗi]: Lựa chọn không hợp lệ, vui lòng chọn số từ 1 đến 5!")