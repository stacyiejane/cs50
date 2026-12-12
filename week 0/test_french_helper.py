from french_helper import clean_word

def test_clean_word() -> None:
    assert clean_word("  BONJOUR  ") == "bonjour"
    assert clean_word("Avenir") == "avenir"