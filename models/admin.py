from models.database import Database


class Admin(Database):
    def add_product(self, name, category_id, description, price, quantity, stock_count):
        query = """
            INSERT INTO products (name, category_id, description, price, quantity, stock_count)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        self.execute(query, (name, category_id, description, price, quantity, stock_count))
        print("Mahsulot qo‘shildi.")

    def view_products(self):
        query = """
            SELECT p.id, p.name, c.name AS category, p.price, p.quantity, p.stock_count
            FROM products p
            JOIN categories c ON p.category_id = c.id
            ORDER BY p.id
        """
        products = self.execute(query, fetch=True)
        if not products:
            print("Hech qanday mahsulot yo‘q.")
            return

        print("\n--- MAHSULOTLAR RO‘YXATI ---")
        for p in products:
            print(f"ID: {p[0]} | {p[1]} | Kategoriya: {p[2]} | Narx: {p[3]} | Miqdor: {p[4]} | Soni: {p[5]}")

    def add_category(self, name, description):
        query = """
            INSERT INTO categories (name, description)
            VALUES (%s, %s)
            ON CONFLICT (name) DO NOTHING
        """
        self.execute(query, (name, description))
        print(f"Kategoriya '{name}' qo‘shildi.")

    def view_categories(self):
        query = "SELECT id, name, description, created_at FROM categories ORDER BY id"
        cats = self.execute(query, fetch=True)
        if not cats:
            print("Hech qanday kategoriya yo‘q.")
            return

        print("\n--- KATEGORIYALAR ---")
        for c in cats:
            print(f"ID: {c[0]} | {c[1]} | Tavsif: {c[2]} | Qo‘shilgan: {c[3]}")

    def delete_category(self, category_id):
        check = self.execute("SELECT id, name FROM categories WHERE id=%s", (category_id,), fetch=True)
        if not check:
            print("Bunday IDli kategoriya topilmadi.")
            return

        confirm = input(f"'{check[0][1]}' kategoriyasini o‘chirishni tasdiqlaysizmi? (ha/yo‘q): ").lower().strip()
        if confirm == "ha":
            self.execute("DELETE FROM categories WHERE id=%s", (category_id,))
            print("Kategoriya o‘chirildi.")
        else:
            print("O‘chirish bekor qilindi.")

    def view_users(self):
        query = "SELECT id, full_name, email, role, is_verified FROM users ORDER BY id"
        users = self.execute(query, fetch=True)
        if not users:
            print("Hech qanday foydalanuvchi yo‘q.")
            return
        print("\n--- FOYDALANUVCHILAR RO‘YXATI ---")
        for u in users:
            verified = True if u[4] else False
            print(f"ID: {u[0]} | {u[1]} | {u[2]} | Role: {u[3]} | Tasdiqlangan: {verified}")

    def delete_user(self, user_id):
        user = self.execute("SELECT id, email, role FROM users WHERE id=%s", (user_id,), fetch=True)
        if not user:
            print("Bunday IDli foydalanuvchi topilmadi.")
            return

        user = user[0]
        if user[2] == "admin":
            print("Admin foydalanuvchini o‘chirish mumkin emas.")
            return

        confirm = input(f"Foydalanuvchi ({user[1]}) ni o‘chirishni tasdiqlaysizmi? (ha/yo‘q): ").lower().strip()
        if confirm == "ha":
            self.execute("DELETE FROM users WHERE id=%s", (user_id,))
            print("Foydalanuvchi o‘chirildi.")
        else:
            print("O‘chirish bekor qilindi.")
