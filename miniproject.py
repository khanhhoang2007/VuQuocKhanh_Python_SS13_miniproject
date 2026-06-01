parking_lot = []
next_id = 1

while True:
    print("\n===== SMART PARKING SYSTEM =====")
    print("1. Check-in xe")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out xe")
    print("5. Thoát")

    try:
        choice = int(input("Chọn chức năng: "))
    except:
        print("ERR-01: Lựa chọn không hợp lệ!")
        continue

    # =====================
    # CHECK-IN
    # =====================
    if choice == 1:

        plate = input("Nhập biển số: ").strip()

        if plate == "":
            print("ERR-02: Biển số không được để trống!")
            continue

        duplicate = False

        for vehicle in parking_lot:
            if vehicle["plate"].upper() == plate.upper():
                duplicate = True
                break

        if duplicate:
            print("ERR-03: Biển số đã tồn tại trong bãi!")
            continue

        while True:
            try:
                vehicle_type = int(input("Loại xe (1-Xe máy | 2-Ô tô): "))

                if vehicle_type in [1, 2]:
                    break

                print("ERR-05: Loại xe không hợp lệ!")

            except:
                print("ERR-05: Loại xe không hợp lệ!")

        while True:
            try:
                entry_time = int(input("Giờ vào: "))
                break
            except:
                print("ERR-06: Giờ vào không hợp lệ!")

        if vehicle_type == 1:
            vehicle_name = "Xe máy"
        else:
            vehicle_name = "Ô tô"

        parking_lot.append(
            {
                "id": next_id,
                "plate": plate.upper(),
                "type": vehicle_name,
                "entry_time": entry_time,
            }
        )

        next_id += 1

        print("Check-in thành công!")

    # =====================
    # BÁO CÁO
    # =====================
    elif choice == 2:

        if len(parking_lot) == 0:
            print("ERR-07: Bãi xe hiện đang trống!")
        else:
            print("-" * 70)
            print(f"{'ID':<5}" f"{'BIỂN SỐ':<20}" f"{'LOẠI XE':<15}" f"{'GIỜ VÀO':<10}")
            print("-" * 70)

            for vehicle in parking_lot:
                print(
                    f"{vehicle['id']:<5}"
                    f"{vehicle['plate']:<20}"
                    f"{vehicle['type']:<15}"
                    f"{vehicle['entry_time']:<10}"
                )

    # =====================
    # TÌM KIẾM
    # =====================
    elif choice == 3:

        plate = input("Nhập biển số cần tìm: ").strip().upper()

        if plate == "":
            print("ERR-02: Biển số không được để trống!")
            continue

        found = False

        for vehicle in parking_lot:

            if vehicle["plate"] == plate:
                found = True

                print("\nThông tin xe:")
                print(vehicle)

                break

        if not found:
            print("ERR-04: Không tìm thấy xe!")

    # =====================
    # CHECK-OUT
    # =====================
    elif choice == 4:

        plate = input("Nhập biển số check-out: ").strip().upper()

        if plate == "":
            print("ERR-02: Biển số không được để trống!")
            continue

        found = False

        for vehicle in parking_lot:

            if vehicle["plate"] == plate:

                found = True

                while True:

                    try:
                        exit_time = int(input("Nhập giờ ra: "))

                        if exit_time < vehicle["entry_time"]:
                            print("ERR-08: Giờ ra phải lớn hơn hoặc bằng giờ vào!")
                            continue

                        break

                    except:
                        print("ERR-09: Giờ ra không hợp lệ!")

                parking_hours = exit_time - vehicle["entry_time"]

                if vehicle["type"] == "Xe máy":
                    fee = parking_hours * 5000
                else:
                    fee = parking_hours * 20000

                print("\n===== HÓA ĐƠN =====")
                print("Biển số:", vehicle["plate"])
                print("Loại xe:", vehicle["type"])
                print("Giờ vào:", vehicle["entry_time"])
                print("Giờ ra:", exit_time)
                print("Số giờ gửi:", parking_hours)
                print("Tổng phí:", fee, "VNĐ")

                parking_lot.remove(vehicle)

                print("Check-out thành công!")

                break

        if not found:
            print("ERR-04: Không tìm thấy xe!")

    # =====================
    # THOÁT
    # =====================
    elif choice == 5:

        print("Đã thoát chương trình!")
        break

    # =====================
    # MENU SAI
    # =====================
    else:
        print("ERR-01: Lựa chọn không hợp lệ!")
