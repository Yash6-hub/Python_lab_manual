print("\n--- Practical 10: Number Base Converter ---")
number      = int(input("Enter a decimal number: "))
target_base = int(input("Enter target base (2, 8, or 16): "))

digits = "0123456789ABCDEF"
result = ""
n      = number

if n == 0:
    result = "0"
else:
    while n > 0:
        remainder = n % target_base
        result    = digits[remainder] + result
        n         = n // target_base

print("Result in base", target_base, ":", result)