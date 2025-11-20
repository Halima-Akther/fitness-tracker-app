from database import Database


class User:
    def __init__(self):
        self.db = Database()
        self.current_user = None

    def create_user(self, username, age, weight, height, goal):
        try:
            self.db.execute_query('''
                INSERT INTO users (username, age, weight, height, goal)
                VALUES (?, ?, ?, ?, ?)
            ''', (username, age, weight, height, goal))
            print(f"✅ User '{username}' created successfully!")
            return True
        except sqlite3.IntegrityError:
            print("❌ Username already exists!")
            return False

    def login(self, username):
        users = self.db.fetch_all(
            "SELECT * FROM users WHERE username = ?", (username,))
        if users:
            self.current_user = users[0]
            print(f"✅ Welcome back, {username}!")
            return True
        else:
            print("❌ User not found!")
            return False

    def get_user_info(self):
        if self.current_user:
            return {
                'id': self.current_user[0],
                'username': self.current_user[1],
                'age': self.current_user[2],
                'weight': self.current_user[3],
                'height': self.current_user[4],
                'goal': self.current_user[5]
            }
        return None
