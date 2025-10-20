from models.admin import Admin


def admin_menu():
    admin = Admin()
    while True:
        print("\n--- ADMIN MENYUSI ---")
        print("1. Mahsulot qo‘shish")
        print("2. Mahsulotlarni ko‘rish")
        print("3. Kategoriya qo‘shish")
        print("4. Kategoriyalarni ko‘rish")
        print("5. Kategoriyani o‘chirish")
        print("6. Foydalanuvchilarni ko‘rish")
        print("7. Foydalanuvchini o‘chirish")
        print("0. Asosiy menyuga qaytish")
        tanlov = input("Tanlang: ").strip()

        if tanlov == "1":
            try:
                name = input("Mahsulot nomi: ").strip()
                category_id = int(input("Kategoriya ID: ").strip())
                description = input("Tavsif: ").strip()
                price = float(input("Narxi (so‘mda): ").strip())
                quantity = input("Miqdori (masalan, 5kg): ").strip()
                stock = int(input("Soni: ").strip())
                admin.add_product(name, category_id, description, price, quantity, stock)
            except ValueError:
                print("Iltimos, son qiymatlarni to‘g‘ri kiriting.")

        elif tanlov == "2":
            admin.view_products()

        elif tanlov == "3":
            name = input("Kategoriya nomi: ").strip()
            description = input("Tavsif: ").strip()
            admin.add_category(name, description)

        elif tanlov == "4":
            admin.view_categories()

        elif tanlov == "5":
            try:
                cat_id = int(input("O‘chiradigan kategoriyaning ID sini kiriting: ").strip())
                admin.delete_category(cat_id)
            except ValueError:
                print("Iltimos, haqiqiy ID kiriting.")

        elif tanlov == "6":
            admin.view_users()

        elif tanlov == "7":
            try:
                uid = int(input("O‘chiradigan foydalanuvchi ID sini kiriting: ").strip())
                admin.delete_user(uid)
            except ValueError:
                print("Iltimos, haqiqiy ID kiriting.")

        elif tanlov == "0":
            print("Asosiy menyuga qaytilmoqda...")
            break

        else:
            print("Noto‘g‘ri tanlov. Qayta urinib ko‘ring.")
