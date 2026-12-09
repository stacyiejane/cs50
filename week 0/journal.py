entry = input("Today's note: ").strip()

with open("notes.txt", "a") as file:
    file.write(entry + "\n")

print("Saved to notes.txt!")