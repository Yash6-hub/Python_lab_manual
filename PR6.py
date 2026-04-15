
print("\n--- Practical 6: Factorial ---")
n = int(input("Enter a non-negative integer: "))

factorial = 1
i = 1
while i <= n:
    factorial = factorial * i
    i = i + 1

print("Factorial of", n, "=", factorial)
