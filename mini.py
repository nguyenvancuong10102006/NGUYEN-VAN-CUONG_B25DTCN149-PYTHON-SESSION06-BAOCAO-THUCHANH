laptop = 0
phone = 0
tablet = 0

while True:
    print("====== Menu cho thủ kho =====")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    choice = int(input("chọn chức năng: "))

    if choice == 1:
        print("====== BÁO CÁO TỒN KHO =====")
        print("\nLaptop: ", laptop * "*", end="")
        print("\nPhone: ", phone)
        print("\ntablet: ", tablet)
    elif choice == 2:
        select = int(input("Sản phẩm bạn muốn nhập là (1-Laptop, 2-phone, 3-tablet): "))
        while True:
            quantity = int(input("Nhập số lượng cần thêm: "))
            if quantity < 0:
                print("Số lượng không hợp lệ yêu cầu nhập lại...!")
            else:
                break;
        if select == 1:
            laptop += quantity
        elif select == 2:
            phone += quantity
        elif select == 3:
            tablet += quantity
        else:
            print("Mặt hàng không hợp lệ...!")
    elif choice == 3:
        export = int(input("Người dùng muốn xuất hàng nào (1-laptop, 2-phone, 3-tablet) "))
        while True:
            quantity = int(input("Nhập số lượng cần xuất: "))
            if quantity < 0:
                print("Số lượng không hợp lệ yêu cầu nhập lại...!")
            else:
                break
        if export == 1 and laptop >= quantity:
            laptop -= quantity
        elif export == 2 and phone >= quantity:
            phone -= quantity
        elif export == 3 and tablet >= quantity:
            tablet -= quantity
        else:
            print("Không đủ hàng giao dịch bị hủy")
        
