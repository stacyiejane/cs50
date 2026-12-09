did_python = input("Did you code today? (yes/no): ").strip().lower() == "yes"
did_french = input("Did you study French today? (yes/no): ").strip().lower() == "yes"

if did_python and did_french:
    print("Double streak! 2040 Stacy Jane is proud.")
elif did_python or did_french:
    print("Halfway there—finish the second one!")
else:
    print("Let's do 15 minutes right now.")