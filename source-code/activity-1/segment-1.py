import hashlib
from itertools import product
from pathlib import Path


target = "d54cc1fe76f5186380a0939d2fc1723c44e8a5f7"
word_file = Path(__file__).with_name("10k-most-common.txt")


def make_words(word):
    """Create case and character-substitution variations of a word."""
    replace = {"o": "0", "l": "1", "i": "1"}
    choices = []
    for letter in word:
        options = {letter.lower(), letter.upper()}
        if letter.lower() in replace:
            options.add(replace[letter.lower()])
        choices.append(options)
    for letters in product(*choices):
        yield "".join(letters)


def find_word():
    with word_file.open("r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            word = line.strip()
            if not word:
                continue
            for guess in make_words(word):
                hashed_word = hashlib.sha1(guess.encode()).hexdigest()
                if hashed_word == target:
                    return guess
    return None


answer = find_word()
if answer:
    print("Found word:", answer)
else:
    print("Word not found")
