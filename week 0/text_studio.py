text = input("Enter a sentence: ").strip()

# 1. Replace spaces with '...' (slow-motion effect)
slow = text.replace(" ", "...")

# 2. Split into words, then rejoin with ' | '
words = text.split()
piped = " | ".join(words)

# 3. Check if 'ai' or 'french' is mentioned (case-insensitive)
mentions_ai = "ai" in text.lower()

# 4. Format numbers cleanly
target_goal = 1000000
progress = 18 / 30 * 100

print("Slowed:", slow)
print("Piped:", piped)
print("Mentions AI?:", mentions_ai)
print(f"Course progress: {progress:.1f}% toward {target_goal:,} lines!")