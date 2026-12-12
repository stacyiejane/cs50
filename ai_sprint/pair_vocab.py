french = ["avenir", "aisance", "étoile"]
english = ["future", "ease", "star"]

for num, (fr, en) in enumerate(zip(french, english), start=1):
    print(f"{num}. {fr} -> {en}")