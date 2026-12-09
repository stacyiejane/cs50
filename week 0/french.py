words = {
    "bonjour": "hello",
    "merci": "thank you",
    "avenir": "future",
}

while True:
    word = input("French word (or 'quit'): ").strip().lower()
    if word == "quit":
        break
    print(words.get(word, "Not in my dictionary yet!"))