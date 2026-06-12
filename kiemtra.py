import logging 
logging.basicConfig(
    filename='product_management.log', 
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s')
product_db = [
    {
        "product_id": "P01",
        "product_name": "Coca Cola",
        "price": 15000,
        "quantity": 15
    },
    {
        "product_id": "P02",
        "product_name": "Pepsi",
        "price":12000,
        "quantity": 20
    },
{
        "product_id": "P03",
        "product_name": "Sprite",
        "price": 20000,
        "quantity": 18
    }
]
def display_products(products):
        print("Danh sách sản phẩm:")
        for product in products:
            print(f"ID: {product['product_id']}, Tên: {product['product_name']}, Giá: {product['price']}, Số lượng: {product['quantity']}")
        logging.info(f" In: {product['product_id']} - {product['product_name']}")

def add_product(products):
    product_id = input("Nhập mã sản phẩm: ").upper()
    if any(product['product_id'] == product_id for product in products):
        print("Mã sản phẩm đã tồn tại")
        return
    if product_id == "":
        print("khong duoc de trong")
        return
    product_name = input("Nhập tên sản phẩm: ").capitalize().title()
    if product_name == "":
        print("khong duoc de trong")
        return
    price = input("Nhập giá sản phẩm: ")
    if price == "":
        print("khong duoc de trong")
        return
    if not price.isdigit():
        print("Giá phải là số")
        return
    if int(price) <= 0:
        print("Giá phải lớn hơn 0")
        return
    price = float(price)
    quantity = input("Nhập số lượng sản phẩm: ")
    if quantity == "":
        print("khong duoc de trong")
        return
    if not quantity.isdigit():
        print("Giá phải là số")
        return
    if int(quantity) <= 0:
        print("Giá phải lớn hơn 0")
        return
    price = int(quantity)

    logging.info(f"Thêm: {product_id} - {product_name}")

    
    new_product = {
        "product_id": product_id,
        "product_name": product_name,
        "price": price,
        "quantity": quantity
    }
    
    products.append(new_product)
    logging.info(f"Added product: {product_id} - {product_name}")

def update_product(products):
    product_id = input("Nhập mã sản phẩm cần cập nhật: ").upper()
    for product in products:
        if product['product_id'] == product_id:
            new_name = input("Nhập tên sản phẩm mới : ").capitalize().title()
            new_price = input("Nhập giá sản phẩm mới : ")
            new_quantity = input("Nhập số lượng sản phẩm mới : ")
            
            if new_name:
                product['product_name'] = new_name
            if new_price:
                if not new_price.isdigit():
                    print("Giá phải là số")
                    return
                if int(new_price) <= 0:
                    print("Giá phải lớn hơn 0")
                    return
                product['price'] = float(new_price)
            if new_quantity:
                if not new_quantity.isdigit():
                    print("Số lượng phải là số")
                    return
                if int(new_quantity) <= 0:
                    print("Số lượng phải lớn hơn 0")
                    return
                product['quantity'] = int(new_quantity)
            
            logging.info(f" Updated product : {product_id} - {product['product_name']}")
            print("Cập nhật sản phẩm thành công")
            return
    
    print("Không tìm thấy sản phẩm ")
    
while True:
    print("===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====")
    print("""
            1. Hiển thị danh sách sản phẩm
            2. Thêm sản phẩm
            3. Cập nhật sản phẩm
            4. Thoát """)
    choice = int(input("Nhap lua chon cua ban :"))
    match choice:
        case 1:
            display_products(product_db)
        case 2:
            add_product(product_db)
        case 3:
            update_product(product_db)
        case 4:
            print("THoátttttttttttttttttt")
            logging.info("System closed.")
            break
        case _:
            print("lua chon khong hop le")