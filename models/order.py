from models.database import Database


class Order(Database):
    def create_order(self, user_id, total_price):
        self.execute(
            "INSERT INTO orders (user_id, total_price, status) VALUES (%s, %s, 'pending')",
            (user_id, total_price)
        )
        print("Buyurtma yaratildi.")
