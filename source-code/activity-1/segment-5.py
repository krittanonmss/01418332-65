hashes_per_second = 2430411
characters = 62  # a-z, A-Z, and 0-9
one_year = 365 * 24 * 60 * 60

length = 1
while True:
    possible_passwords = characters ** length
    break_time = possible_passwords / hashes_per_second
    if break_time >= one_year:
        break
    length += 1

print("Minimum password length:", length)
print(f"Worst-case time: {break_time / 31536000:.2f} years")
