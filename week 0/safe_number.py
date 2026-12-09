try:
    age = int(input("How old are you? "))
    print(f"In 2040, you'll be {age + 14}!")
except ValueError:
    print("Oops! Please type a whole number.")