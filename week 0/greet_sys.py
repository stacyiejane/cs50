import sys

if len(sys.argv) < 2:
    print("Usage: python3 greet_sys.py <your_name>")
else:
    print(f"Bonjour, {sys.argv[1]}!")