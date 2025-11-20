from user import User
from workout import Workout
from nutrition import Nutrition


class FitnessTracker:
    def __init__(self):
        self.user_manager = User()
        self.workout_tracker = None
        self.nutrition_tracker = None

    def start(self):
        print("🏋️‍♂️ Welcome to Fitness Tracker App! 🏋️‍♂️")

        while True:
            if not self.user_manager.current_user:
                self.show_main_menu()
            else:
                self.show_dashboard()

    def show_main_menu(self):
        print("\n" + "="*40)
        print("1. Create New Account")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose an option (1-3): ")

        if choice == '1':
            self.create_account()
        elif choice == '2':
            self.login()
        elif choice == '3':
            print(" Thank you for using Fitness Tracker!")
            exit()
        else:
            print("❌ Invalid choice!")

    def create_account(self):
        print("\n--- Create New Account ---")
        username = input("Username: ")
        age = int(input("Age: "))
        weight = float(input("Weight (kg): "))
        height = float(input("Height (cm): "))
        goal = input("Fitness Goal: ")

        if self.user_manager.create_user(username, age, weight, height, goal):
            self.user_manager.login(username)
            user_info = self.user_manager.get_user_info()
            self.workout_tracker = Workout(user_info['id'])
            self.nutrition_tracker = Nutrition(user_info['id'])

    def login(self):
        print("\n--- Login ---")
        username = input("Username: ")
        if self.user_manager.login(username):
            user_info = self.user_manager.get_user_info()
            self.workout_tracker = Workout(user_info['id'])
            self.nutrition_tracker = Nutrition(user_info['id'])

    def show_dashboard(self):
        user_info = self.user_manager.get_user_info()
        print(f"\n Welcome, {user_info['username']}!")
        print(f" Your Goal: {user_info['goal']}")

        calories_burned = self.workout_tracker.get_calories_burned_today()
        calories_consumed = self.nutrition_tracker.get_calories_consumed_today()
        net_calories = calories_consumed - calories_burned

        print(f" Calories Burned Today: {calories_burned}")
        print(f" Calories Consumed Today: {calories_consumed}")
        print(f" Net Calories: {net_calories}")

        print("\n1. Add Workout")
        print("2. Add Food")
        print("3. View Workout History")
        print("4. View Nutrition History")
        print("5. Logout")

        choice = input("Choose an option (1-5): ")

        if choice == '1':
            self.add_workout()
        elif choice == '2':
            self.add_food()
        elif choice == '3':
            self.view_workout_history()
        elif choice == '4':
            self.view_nutrition_history()
        elif choice == '5':
            self.user_manager.current_user = None
            print("✅ Logged out successfully!")
        else:
            print("❌ Invalid choice!")

    def add_workout(self):
        print("\n--- Add Workout ---")
        workout_type = input("Workout Type (e.g., Running, Weightlifting): ")
        duration = int(input("Duration (minutes): "))
        calories_burned = float(input("Calories Burned: "))

        self.workout_tracker.add_workout(
            workout_type, duration, calories_burned)

    def add_food(self):
        print("\n--- Add Food ---")
        food_item = input("Food Item: ")
        calories = float(input("Calories: "))
        protein = float(input("Protein (g): "))
        carbs = float(input("Carbs (g): "))
        fat = float(input("Fat (g): "))

        self.nutrition_tracker.add_food(
            food_item, calories, protein, carbs, fat)

    def view_workout_history(self):
        print("\n--- Workout History ---")
        workouts = self.workout_tracker.get_workout_history()

        if not workouts:
            print("No workouts recorded yet!")
            return

        for workout in workouts:
            print(
                f" {workout[5]} | {workout[2]} | {workout[3]}min | {workout[4]}cal")

    def view_nutrition_history(self):
        print("\n--- Nutrition History ---")
        nutrition = self.nutrition_tracker.get_nutrition_history()

        if not nutrition:
            print("No food items recorded yet!")
            return

        for item in nutrition:
            print(
                f" {item[7]} | {item[2]} | {item[3]}cal | P:{item[4]}g C:{item[5]}g F:{item[6]}g")
