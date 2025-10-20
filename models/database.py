from config.db_config import get_connection


class Database:
    def __init__(self):
        self.conn = get_connection()
        self.cur = self.conn.cursor()

    def execute(self, query, params=None, fetch=False):
        self.cur.execute(query, params or ())
        if fetch:
            return self.cur.fetchall()
        self.conn.commit()

    def __del__(self):
        self.cur.close()
        self.conn.close()
