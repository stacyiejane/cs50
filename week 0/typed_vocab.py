def lookup_word(vocab: dict[str, str], word: str) -> str | None:
    return vocab.get(word)

french_words: dict[str, str] = {
    "avenir": "future",
    "aisance": "ease",
}

print(lookup_word(french_words, "avenir"))
print(lookup_word(french_words, "bonjour"))