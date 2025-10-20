from models.user import User
from menus.admin_menu import admin_menu
from menus.user_menu import user_menu


def main_menu():
    user_model = User()
    while True:
        print("\n--- ASOSIY MENYU ---")
        print("1. Ro‘yxatdan o‘tish")
        print("2. Login qilish")
        print("0. Chiqish")
        tanlov = input("Tanlang: ").strip()

        if tanlov == "1":
            full_name = input("Ismingiz: ").strip()
            email = input("Email: ").strip()
            user_model.register(full_name, email)

        elif tanlov == "2":
            email = input("Email: ").strip()
            password = input("Parol: ").strip()
            data = user_model.login(email, password)
            if not data:
                print("Noto‘g‘ri email yoki parol!")
                continue
            # Sizning User.login foydalanuvchini (id, full_name, role) tarzida qaytarishi kutiladi
            user_id, full_name, role = data
            if role == "admin":
                admin_menu()
            else:
                user_menu(user_id, full_name)

        elif tanlov == "0":
            print("Dasturdan chiqilyapti. Xayr!")
            break

        else:
            print("Noto‘g‘ri tanlov. Qayta urinib ko‘ring.")
