class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = base_price
        self.__is_available = True

    @property
    def base_price(self):
        return self.__base_price
    
    @base_price.setter
    def base_price(self, new_price):
        if new_price <= 0:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")
            return
        
        self.__base_price = new_price
    
    @property
    def is_available(self):
        return self.__is_available
    
    def toggle_availability(self):
        self.__is_available = not self.__is_available

    def calculate_selling_price(self):
        return int(self.__base_price + self.__base_price * MenuItem.service_charge)
    
    @classmethod
    def update_service_charge(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.service_charge = new_rate

    @staticmethod
    def is_valid_item_id(item_code):
        if len(item_code) != 4:
            return False
        if not item_code[:2].isalpha():
            return False
        if not item_code[:2].isupper():
            return False
        if not item_code[:2].isdigit():
            return False
        
        return True
    
menu_db = [
    MenuItem("CF01", "Cà phê đen", 35000),
    MenuItem("CF02", "Bạc xỉu", 45000),
    MenuItem("TE01", "Trà đào cam sả", 50000)
]

def find_item(item_id):
    for item in menu_db:
        if item.item_id == item_id:
            return item
        return None
    
while True:
    print("=====Hệ thống quản lí thực đơn Rikkei=====")
    print("1. Xem thực đơn và giá niêm yết")
    print("2. Thêm món mới vào menu")
    print("3. Cập nhật trạng thái(Còn hàng/ Hết hàng)")
    print("4. Điều chỉnh giá gốc của món")
    print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
    print("6. Thoát chương trình.")
    print("=" * 50)

    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        print("Thực đơn Rikkei Coffee")

        for index, item in enumerate(menu_db, start= 1):
            status = ("Đang bán"
                      if item.is_available
                      else "Hết hàng"
            )
        print(f"{index}. Mã: {item.item_id} | " 
              f"Tên: {item.item_name: <15} | "
              f"Trạng thái: {status: <8} | " 
              f"{item.calculate_selling_price():,} VNĐ")
        
    elif choice == "2":
        print("Thêm món mới vào menu")

        item_id = input("Nhập mã món: ").strip()

        if not MenuItem.is_valid_item_id(item_id):
            print("Mã món không hợp lệ!")
            print("Tên món phải có 2 chữ cái in hoa và 2 chữ số. VD: CF01")
            continue

        if find_item(item_id):
            print("Món đã tồn tại!")
            continue

        

