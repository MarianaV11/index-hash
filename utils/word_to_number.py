def word_to_number(word: str) -> int:
    return sum(ord(c) for c in word)
