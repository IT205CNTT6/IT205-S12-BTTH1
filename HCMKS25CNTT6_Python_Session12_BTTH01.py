



cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]



while True:
    print("==================================================\n"
                    "SHOPEE CART MANAGEMENT SYSTEM\n"
          "==================================================\n"

        "1. Xem chi tiết giỏ hàng & Tính tổng tiền\n"
        "2. Thêm sản phẩm mới / Cộng dồn số lượng\n"
        "3. Cập nhật số lượng của một sản phẩm\n"
        "4. Xóa sản phẩm khỏi giỏ hàng\n"
        "5. Thoát chương trình\n"

        "--------------------------------------------------\n")
    choice = int(input("Mời bạn chọn chức năng (1-5): "))

    match choice:
        case 1:
            print("--- CHI TIẾT GIỎ HÀNG ---\n")
            print(f"{'STT':<6}| {'Mã SP':<11}| {'Tên Sản Phẩm':<21}| {'SL':<6}| {'Đơn Giá':<16}| {'Thành tiền' :<15}")
            total_money = 0
            total_number = 0
            for index, value in enumerate (cart_items, start = 1):
                total_item = value['number'] * value['price']
                total_money += total_item
                total_number += value['number']
                print(f"{index:<5} | {value['id']:<10} | {value['name']:<20} | {value['number']:<5} | {value['price']:<15} | {total_item:<15}")
            print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_number} ")
            print(f"=> TỔNG TIỀN THANH TOÁN {total_money}đ")


        case 2:
            product_id = input("Nhập mã sản phẩm: ").upper()
            product_name = input("Nhập tên sản phẩm: ")
            while True:
                product_number = input("Nhập vào số lượng: ")
                if product_number.isdigit():
                    product_number = int(product_number)
                    break
                else:
                    print("Số lượng không hợp lệ!")
            while True:
                product_price = input("Nhập vào đơn giá: ")
                if product_price.isdigit():
                    product_price = int(product_price)
                    break
                else:
                    print("Đơn giá không hợp lệ!")
            
            for item in cart_items:
                if product_id == item['id'] :
                    print("Mã sản phẩm đã tồn tại!")
                    item['number'] += product_number
                
            cart_items.append({
                "id": product_id,
                "name": product_name,
                "number": product_number,
                "price": product_price
            }) 
            print("Đã thêm thành công!")


        case 3:
            update_id = input("Nhập mã sản phẩm cần cập nhật: ")
            while True:
                update_number = input("Nhập vào số lượng cần thay đổi: ")
                if update_number.isdigit():
                    update_number = int(update_number)
                    break
                else:
                    print("Số lượng không hợp lệ!")
                
            found = False
            for index, value in enumerate (cart_items, start = 0):
                if(update_id == value.get("id")):
                    print("Có tồn tại! Tiến hành cập nhật!")
                    cart_items[index]['number'] = update_number
                    found =True
                    brek
            if not found:
                print("Không tồn tại!")


        case 4:
            del_pro_id = input("Nhập vào id cần xóa: ")
            found = False 
            for inde, value in enumerate(cart_items, strat = 0):
                if del_pro_id == value.get("id"):
                    print("Có tồn tại! Tiến hàng xóa")
                    del cart_items[index]
                    found = True
                    break
            if not found:
                print("Không có tồn tại")

        case 5:
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")
                



        


