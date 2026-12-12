def clean_word(word: str) -> str:
    return word.strip().lower()

if __name__ == "__main__":
    print(clean_word("  BONJOUR  "))