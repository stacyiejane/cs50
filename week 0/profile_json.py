import json

profile = {
    "name": "Stacy Jane",
    "goal": "AI Engineer",
    "skills": ["Python", "French C2"]
}

# 1. Save dictionary to profile.json
with open("profile.json", "w") as file:
    json.dump(profile, file, indent=2)

# 2. Load it back as a Python dictionary
with open("profile.json", "r") as file:
    loaded = json.load(file)
    print("Loaded goal:", loaded["goal"])
    print("Skills:", loaded["skills"])