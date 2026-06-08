parking_lot = []
next_id = 1

while True:
    print("=========================================================")
    print("               QUẢN LÝ BÃI XE - SMART PARKING            ")
    print("=========================================================")
    print("1. Check-in (Đăng ký xe vào)")
    print("2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Check-out (Xử lý xe ra & Tính phí)")
    print("5. Thoát chương trình")
    print("=========================================================")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == "1":
        plate = input("Nhập biển số xe: ").strip().upper()
        if not plate:
            print("[Lỗi]: Biển số xe không được để trống!")
            continue

        is_duplicate = False
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                is_duplicate = True
                break
        if is_duplicate:
            print("[Lỗi]: Biển số xe này đã tồn tại trong bãi!")
            continue

        while True:
            try:
                vehicle_type = int(input("Nhập loại xe (1: Xe máy, 2: Ô tô): "))
                if vehicle_type in [1, 2]:
                    break
                print("[Lỗi]: Loại xe phải là 1 (Xe máy) hoặc 2 (Ô tô)!")
            except ValueError:
                print("[Lỗi]: Vui lòng nhập số nguyên 1 hoặc 2!")

        while True:
            try:
                entry_time = int(input("Nhập giờ vào (0-23): "))
                if 0 <= entry_time <= 23:
                    break
                print("[Lỗi]: Giờ vào phải nằm trong khoảng từ 0 đến 23!")
            except ValueError:
                print("[Lỗi]: Vui lòng nhập số nguyên hợp lệ!")

        parking_lot.append({
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        })
        next_id += 1
        print("[Thành công]: Xe đã vào bãi.")

    elif choice == "2":
        if not parking_lot:
            print("[Thông báo: Bãi xe hiện đang trống!]")
            continue

        print()
        print(f"{'ID':<6} | {'Biển số xe':<16} | {'Loại xe':<10} | {'Giờ vào':<7}")
        print("---------------------------------------------------------")
        for vehicle in parking_lot:
            type_str = "Xe máy" if vehicle["type"] == 1 else "Ô tô"
            print(f"{vehicle['id']:<6} | {vehicle['plate']:<16} | {type_str:<10} | {vehicle['entry_time']:<7}")
        print()

    elif choice == "3":
        target_plate = input("Nhập biển số xe cần tìm: ").strip().upper()
        if not target_plate:
            print("[Lỗi]: Vui lòng nhập biển số để tìm kiếm!")
            continue

        found_vehicle = None
        for vehicle in parking_lot:
            if vehicle["plate"] == target_plate:
                found_vehicle = vehicle
                break

        if found_vehicle:
            print(f"Thông tin chi tiết: {found_vehicle}")
        else:
            print(f"[Lỗi]: Không tìm thấy biển số {target_plate} trong hệ thống!")

    elif choice == "4":
        target_plate = input("Nhập biển số xe cần ra: ").strip().upper()
        if not target_plate:
            print("[Lỗi]: Vui lòng nhập biển số xe cần ra!")
            continue

        found_vehicle = None
        for vehicle in parking_lot:
            if vehicle["plate"] == target_plate:
                found_vehicle = vehicle
                break

        if not found_vehicle:
            print(f"[Lỗi]: Không tìm thấy biển số {target_plate} trong hệ thống!")
            continue

        while True:
            try:
                exit_time = int(input("Nhập giờ ra: "))
                if exit_time < found_vehicle["entry_time"]:
                    print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                    continue
                break
            except ValueError:
                print("[Lỗi]: Vui lòng nhập số nguyên hợp lệ cho giờ ra!")

        hours = exit_time - found_vehicle["entry_time"]
        if found_vehicle["type"] == 1:
            fee = hours * 5000 if hours > 0 else 5000
        else:
            fee = hours * 15000 if hours > 0 else 15000

        print(f"Tổng phí phải trả: {fee} VNĐ")
        print(f"[Thành công]: Đã xóa xe ID {found_vehicle['id']} thành công!")
        parking_lot.remove(found_vehicle)

    elif choice == "5":
        print("thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")