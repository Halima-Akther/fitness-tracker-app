from database import Database
from datetime import datetime


class Nutrition:
    def __init__(self, user_id):
        self.db = Database()
        self.user_id = user_id

    def add_food(self, food_item, calories, protein, carbs, fat):
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.db.execute_query('''
            INSERT INTO nutrition (user_id, food_item, calories, protein, carbs, fat, date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (self.user_id, food_item, calories, protein, carbs, fat, date))
        print("✅ Food item added successfully!")

    def get_nutrition_history(self):
        nutrition = self.db.fetch_all('''
            SELECT * FROM nutrition 
            WHERE user_id = ? 
            ORDER BY date DESC
        ''', (self.user_id,))
        return nutrition

    def get_calories_consumed_today(self):
        today = datetime.now().strftime("%Y-%m-%d")
        result = self.db.fetch_all('''
            SELECT SUM(calories) FROM nutrition 
            WHERE user_id = ? AND date LIKE ?
        ''', (self.user_id, f"{today}%"))
        return result[0][0] or 0
