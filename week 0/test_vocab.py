def word_length(word: str) -> int:
    return len(word.strip())

def test_word_length() -> None:
    assert word_length("avenir") == 6
    assert word_length("  aisance  ") == 7
    assert word_length("") == 0