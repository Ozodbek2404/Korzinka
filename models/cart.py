from models.database import Database


class Cart(Database):
    def add_to_cart(self, user_id, product_id, quantity):
        query = """
            INSERT INTO cart (user_id, product_id, quantity)
            VALUES (%s, %s, %s)
            ON CONFLICT (user_id, product_id)
            DO UPDATE SET quantity = cart.quantity + EXCLUDED.quantity
        """
        self.execute(query, (user_id, product_id, quantity))
        print("Mahsulot savatga qo‘shildi.")

    def view_cart(self, user_id):
        query = """
            SELECT p.name, c.quantity, p.price, (p.price * c.quantity)
            FROM cart c
            JOIN products p ON c.product_id = p.id
            WHERE c.user_id = %s
        """
        items = self.execute(query, (user_id,), fetch=True)
        total = 0
        for i in items:
            print(f"{i[0]} x {i[1]} = {i[3]} so‘m")
            total += i[3]
        print(f"🧾 Umumiy summa: {total} so‘m")
        return total
