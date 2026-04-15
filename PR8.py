print("\n--- Practical 8: Sort a List of Numbers ---")
n = int(input("How many numbers? "))

numbers = []
i = 0
while i < n:
    num = float(input("Enter number " + str(i + 1) + ": "))
    numbers.append(num)
    i = i + 1

print("1. Ascending")
print("2. Descending")
order = input("Enter choice: ")

# Bubble Sort (manual)
i = 0
while i < len(numbers):
    j = 0
    while j < len(numbers) - i - 1:
        if order == "1":
            if numbers[j] > numbers[j + 1]:
                temp           = numbers[j]
                numbers[j]     = numbers[j + 1]
                numbers[j + 1] = temp
        else:
            if numbers[j] < numbers[j + 1]:
                temp           = numbers[j]
                numbers[j]     = numbers[j + 1]
                numbers[j + 1] = temp
        j = j + 1
    i = i + 1

print("Sorted List:", numbers)