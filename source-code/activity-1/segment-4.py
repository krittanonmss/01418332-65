hashes_per_second = 2430411
characters = 62  # a-z, A-Z, and 0-9
password_length = 8

possible_passwords = characters ** password_length
worst_time = possible_passwords / hashes_per_second
average_time = worst_time / 2

print("Possible passwords:", f"{possible_passwords:,}")
print(f"Average time: {average_time:.2f} seconds")
print(f"Worst-case time: {worst_time:.2f} seconds")
print(f"Worst-case time: {worst_time / 3600:.2f} hours")
print(f"Worst-case time: {worst_time / 86400:.2f} days")
print(f"Worst-case time: {worst_time / 31536000:.2f} years")
