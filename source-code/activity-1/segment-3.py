import hashlib
import time


password = "ThaiLanD"
times = 100000

start = time.perf_counter()

for _ in range(times):
    hashlib.sha1(password.encode()).hexdigest()

total_time = time.perf_counter() - start
average_time = total_time / times

print("Password:", password)
print("Number of hashes:", times)
print(f"Total time: {total_time:.6f} seconds")
print(f"Average time per SHA-1 hash: {average_time:.9f} seconds")
print(f"Hashes per second: {times / total_time:,.0f}")
