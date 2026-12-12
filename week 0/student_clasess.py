class Student:
    def __init__(self, name, goal):
        self.name = name
        self.goal = goal

    def introduce(self):
        print(f"Hi, I'm {self.name} and I'm becoming an {self.goal}!")

stacy = Student("Stacy Jane", "AI Engineer")
stacy.introduce()