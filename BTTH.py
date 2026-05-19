while True:
    count = int(input("Nhập số lượng nhân viên cần quản lý: "))

    for i in range(count):
        print(f"\nNhân viên thứ {i + 1}")

        name = input("Nhập tên nhân viên: ")
        date = int(input("Nhập số ngày đi làm: "))

        print("\nThông tin nhân viên")
        print(f"Tên: {name}")
        print(f"Số ngày đi làm: {date}")

        if date < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")

    tieptuc = input("\nTiếp tục chương trình? (y/n): ")

    if tieptuc == 'n':
        print("Chương trình kết thúc.")
        break