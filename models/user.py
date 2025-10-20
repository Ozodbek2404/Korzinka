import random
from utils.email_sender import send_verification_code
from models.database import Database


class User(Database):
    def register(self, full_name, email):
        code = str(random.randint(100000, 999999))
        send_verification_code(email, code)
        print(f"Kod {email} manziliga yuborildi.")

        user_code = input("Kodni kiriting: ")
        if user_code != code:
            print("Noto‘g‘ri kod!")
            return

        password = input("Yangi parol yarating: ")
        query = """
            INSERT INTO users (full_name, email, password_hash, is_verified)
            VALUES (%s, %s, %s, TRUE)
        """
        self.execute(query, (full_name, email, password))
        print("Muvaffaqiyatli ro‘yxatdan o‘tildi!")

    def login(self, email, password):
        query = "SELECT id, full_name, role FROM users WHERE email=%s AND password_hash=%s"
        user = self.execute(query, (email, password), fetch=True)
        return user[0] if user else None
