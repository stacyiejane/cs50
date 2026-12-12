import re

email = input("Email: ").strip()

if re.search(r"^\w+@\w+\.(com|org|edu)$", email):
    print("Valid!")
else:
    print("Invalid!")