import random
from random import choice


class Student:
    def __init__(self, full_name, years, score):
        self.full_name = full_name
        self.years = years
        self.score = score
        self.skills = 1
        self.money = 0

    def introduce(self):
        print(f'I am a student {self.full_name} with age {self.years} and score {self.score}.')
        print(f"I am a student I'm {self.years} years old.")
        print(f"My skills are: {self.skills} xp.")
        print(f"I have {self.money} UAH.")

    def grow_up(self):
        self.years += 1

    def study(self):
        print("Studying...")
        self.score += 1

    def chill(self):
        print("Chilling...")
        self.skills -= 1

    def work(self):
        pay = random.randint(5, 15)
        fatigue = random.randint(1, 3)

        self.money += pay
        self.skills -= fatigue
        print(f"Working... Earned {pay} UAH, lost {fatigue} skills.")


mark = Student("Mark Till", 22, 37)

for day in range(1, 366):
    print(f"Day {day}:")
    action_choice = random.randint(0, 2)

    if action_choice == 0:
        mark.chill()
    elif action_choice == 1:
        mark.study()
    else:
        mark.work()

    print(f"  Score: {mark.score}, Skills: {mark.skills}, Money: {mark.money}")

print("\n--- Рік минув ---")

mark.grow_up()

mark.introduce()