from models.product import Product
from models.cart import Cart
from models.order import Order


def user_menu(user_id, full_name):
    product = Product()
    cart = Cart()
    order = Order()

    while True:
        print(f"\n👤 {full_name}")
        print("1. Kategoriyadagi mahsulotlarni ko‘rish")
        print("2. Savatni ko‘rish")
        print("3. Xarid qilish")
        print("0. Chiqish")
        tanlov = input("Tanlang: ")

        if tanlov == "1":
            cat_id = int(input("Kategoriya ID: "))
            product.view_by_category(cat_id)
            pid = int(input("Mahsulot ID: "))
            qty = int(input("Soni: "))
            cart.add_to_cart(user_id, pid, qty)

        elif tanlov == "2":
            cart.view_cart(user_id)

        elif tanlov == "3":
            total = cart.view_cart(user_id)
            if input("Xarid qilasizmi? (ha/yo‘q): ") == "ha":
                order.create_order(user_id, total)

        elif tanlov == "0":
            break
