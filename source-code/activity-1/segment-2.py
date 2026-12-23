import hashlib
import time
from pathlib import Path


word_file = Path(__file__).with_name("10k-most-common.txt")
table_file = Path(__file__).with_name("rainbow-table.txt")

start = time.perf_counter()
count = 0

with word_file.open("r", encoding="utf-8", errors="ignore") as words:
    with table_file.open("w", encoding="utf-8") as table:
        for line in words:
            word = line.strip()
            if not word:
                continue

            changed_word = word.lower().translate(str.maketrans("oli", "011"))

            for guess in (word, changed_word):
                hashed_word = hashlib.sha1(guess.encode()).hexdigest()
                table.write(f"{hashed_word} {guess}\n")
                count += 1

elapsed = time.perf_counter() - start
size = table_file.stat().st_size

print("Number of entries:", count)
print(f"Creation time: {elapsed:.4f} seconds")
print(f"Table size: {size} bytes ({size / 1024:.2f} KB)")
