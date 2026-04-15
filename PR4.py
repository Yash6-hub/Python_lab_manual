print("\n--- Practical 4: Average of a List of Numbers ---")
n = int(input("How many numbers? "))

total = 0
i = 0
while i < n:
    num   = float(input("Enter number " + str(i + 1) + ": "))
    total = total + num
    i = i + 1

average = total / n
print("Average =", average)