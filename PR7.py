print("\n--- Practical 7: Palindrome Checker ---")
word = input("Enter a string: ")

# Convert to lowercase manually (without .lower())
lower_word = ""
for ch in word:
    if "A" <= ch <= "Z":
        lower_word = lower_word + chr(ord(ch) + 32)
    elif ch != " ":
        lower_word = lower_word + ch

# Reverse manually
reversed_word = ""
i = len(lower_word) - 1
while i >= 0:
    reversed_word = reversed_word + lower_word[i]
    i = i - 1

if lower_word == reversed_word:
    print(word, "is a Palindrome.")
else:
    print(word, "is NOT a Palindrome.")