class Order():
    def __init__(self,id,customer_name,product_name,unit_price,quantity,shipping_fee,voucher):
        self.id = id
        self.customer_name = customer_name
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity
        self.shipping_fee = shipping_fee
        self.voucher = voucher
        self.total_amount = 0
        self.order_type = ""

    def caculate_total_amount(self):
            self.total_amount = self.unit_price * self.quantity + self.shipping_fee - self.voucher

    def classify_order(self):
            if self.total_amount < 500000:
                self.order_type = "Nhỏ"
            elif self.total_amount < 2000000:
                self.order_type = "Trung bình"
            elif self.total_amount < 10000000:
                self.order_type = "Lớn"
            else :
                self.order_type = "VIP"

    @staticmethod
    def check_input(prompt):
            while True:
                input_value = input(prompt)
                if not input_value:
                    print("Không được rỗng!")
                    continue
                
                return input_value
            
    @staticmethod
    def check_input_num(prompt):
            while True:
                input_value = input(prompt)
                if not input_value:
                    print("Không được rỗng!")
                    continue
                try:
                    value = int(input_value)
                    if value < 0:
                        print("Vui lòng nhập lớn hơn 0")
                        continue
                except ValueError:
                    print("Vui lòng nhập số!")
                    continue
                return value

            


class OrderManager():
    def __init__(self):
        self.orders = []
    
    def add_order(self):
        while True:
            or_id = Order.check_input("Nhập vào mã đơn hàng: ")
            for bill in self.orders:
                if bill.id.lower() == or_id.lower():
                    print("Mã đơn hàng không được trùng!")
                    break
            else:
                break
        or_cust = Order.check_input("Nhập vào tên khách hàng: ")
        or_pro = Order.check_input("Nhập vào tên sản phẩm: ")
        or_price = Order.check_input_num("Nhập vào đơn giá: ")
        while True:
            or_quantity = Order.check_input_num("Nhập vào số lượng: ")
            if or_quantity <= 0 or or_quantity >1000:
                print("Số lượng phải là số nguyên từ 1 đến 1000")
                continue
            break
        or_fee = Order.check_input_num("Nhập vào phí vận chuyển: ")
        or_vou = Order.check_input_num("Nhập vào voucher: ")
        new_or = Order(or_id,or_cust,or_pro,or_price,or_quantity,or_fee,or_vou)
        new_or.caculate_total_amount()
        new_or.classify_order()
        self.orders.append(new_or)
        print("Thêm thành công!")

    def show_all(self):
        if not self.orders:
            print("Danh sách đơn hàng đang rỗng!")
            return
        print(f"{"Mã đơn hàng":<15}|{"Tên khách hàng":<20}|{"Tên sản phẩm":<20}|{"Đơn giá":<10}|{"Số lượng":<10}|{"Phí vận chuyển":<20}|{"Voucher":<10}|{"Tổng tiền":<20}|{"Phân loại đơn hàng":<20}")
        for bill in self.orders:
            print(f"{bill.id:<15}|{bill.customer_name:<20}|{bill.product_name:<20}|{bill.unit_price:<10}|{bill.quantity:<10}|{bill.shipping_fee:<20}|{bill.voucher:<10}|{bill.total_amount:<20}|{bill.order_type:<20}")
    
    def update_order(self):
        if not self.orders:
            print("Danh sách đơn hàng đang rỗng!")
            return
        find_id = Order.check_input("Nhập vào mã đơn hàng cần cập nhật: ")
        for order in self.orders:
            if find_id.lower() == order.id.lower():
                order.customer_name = Order.check_input("Nhập vào tên khách hàng: ")
                order.product_name = Order.check_input("Nhập vào tên sản phẩm: ")
                order.unit_price = Order.check_input_num("Nhập vào đơn giá: ")
                while True:
                    order.quantity = Order.check_input_num("Nhập vào số lượng: ")
                
                    if order.quantity <= 0 or order.quantity >1000:
                        print("Số lượng phải là số nguyên từ 1 đến 1000")
                        continue
                    break
                order.shipping_fee = Order.check_input_num("Nhập vào phí vận chuyển: ")
                order.voucher = Order.check_input_num("Nhập vào voucher: ")
                order.caculate_total_amount()
                order.classify_order()
                print("Cập nhật thành công!")
                break
        else:
            print("Không tìm thấy!")


    def delete_order(self):
        if not self.orders:
            print("Danh sách đơn hàng đang rỗng!")
            return
        find_id = Order.check_input("Nhập vào mã đơn hàng cần xóa: ")
        for order in self.orders:
            if find_id.lower() == order.id.lower():
                print("Tìm thấy")
                while True:
                    choice = input("Bạn có chắc muốn xóa đơn hàng này không(Y/N): ").upper()
                    match choice:
                        case "Y":
                            self.orders.remove(order)
                            print("Xóa đơn hàng thành công!")
                            return
                        case "N":
                            print("Đã hủy thao tác")
                            return
                        case _:
                            print("Lựa chon không hợp lệ!")
                            
        else:
            print("Không tìm thấy đơn hàng cần xóa")
            


    def search_order(self):
        flag = False
        if not self.orders:
            print("Danh sách đơn hàng đang rỗng!")
            return
        print("1. Tìm theo tên khách hàng")
        print("2. Tìm theo tên sản phẩm")
        choice = input("Nhập lựa chọn: ")
        match choice:
            case "1":
                find_name = Order.check_input("Nhập từ khóa tìm kiếm: ")
                for bill in self.orders:
                    if find_name.lower() in bill.customer_name.lower():
                        flag = True
                        print(f"{bill.id:<15}|{bill.customer_name:<20}|{bill.product_name:<20}|{bill.unit_price:<10}|{bill.quantity:<10}|{bill.shipping_fee:<20}|{bill.voucher:<10}|{bill.total_amount:<20}|{bill.order_type:<20}")
            case "2":
                find_name = Order.check_input("Nhập từ khóa tìm kiếm: ")
                for bill in self.orders:
                    if find_name.lower() in bill.product_name.lower():
                        flag = True
                        print(f"{bill.id:<15}|{bill.customer_name:<20}|{bill.product_name:<20}|{bill.unit_price:<10}|{bill.quantity:<10}|{bill.shipping_fee:<20}|{bill.voucher:<10}|{bill.total_amount:<20}|{bill.order_type:<20}")
            case _:
                print("Lựa chọn không hợp lệ!")
                return
        if flag == False:
            print("Không tìm thấy!")




def menu():
    print("==============MENU===============")
    print("1. Hiện thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Cập nhật đơn hàng")
    print("4. Xóa đơn hàng")
    print("5. Tìm kiếm đơn hàng")
    print("6. Thoát")
    print("=================================")

def main():
    order_list = OrderManager()
    order_list.orders = [
        Order("B001","Tu","Bàn phím",200000,1,50000,20000)
    ]
    
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                order_list.show_all()
            case "2":
                order_list.add_order()
            case "3":
                order_list.update_order()
            case "4":
                order_list.delete_order()
            case "5":
                order_list.search_order()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý đơn hàng!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")



main()