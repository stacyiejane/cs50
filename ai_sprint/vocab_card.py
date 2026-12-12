from dataclasses import dataclass

@dataclass
class VocabCard:
    french: str
    english: str
    mastered: bool = False

card = VocabCard("avenir", "future")
print(card)
print(card.french, "->", card.english)