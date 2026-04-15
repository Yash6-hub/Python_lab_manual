print("\n--- Practical 3: Random Password Generator ---")
length = int(input("Enter password length: "))

import random

all_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
total     = len(all_chars)

password = ""
i = 0
while i < length:
    index    = random.randint(0, total - 1)
    password = password + all_chars[index]
    i = i + 1

print("Generated Password:", password)