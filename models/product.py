from models.database import Database


class Product(Database):
    def view_by_category(self, category_id):
        query = "SELECT id, name, price, quantity FROM products WHERE category_id = %s"
        products = self.execute(query, (category_id,), fetch=True)
        for p in products:
            print(f"{p[0]}. {p[1]} - {p[2]} so‘m ({p[3]})")
