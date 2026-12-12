raw_words: list[str] = ["  Avenir ", "étoile", "  AISANCE", "clé"]

# Clean every word in 1 line
cleaned = [word.strip().lower() for word in raw_words]

# Keep only words longer than 4 letters
long_words = [word for word in cleaned if len(word) > 4]

print("Cleaned:", cleaned)
print("Long words:", long_words)