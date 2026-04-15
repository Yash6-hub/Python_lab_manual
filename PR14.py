print("\n--- Practical 14: CSV Column Average ---")

# Create sample CSV
file = open("data.csv", "w")
file.write("Name,Marks\nAlice,85\nBob,90\nCharlie,78\nDiana,92\n")
file.close()

# Read file manually
file  = open("data.csv", "r")
lines = file.readlines()
file.close()

# Get column index manually
header    = lines[0].strip().split(",")
col_index = 1   # Marks column

total = 0
count = 0
i = 1
while i < len(lines):
    row   = lines[i].strip().split(",")
    value = float(row[col_index])
    total = total + value
    count = count + 1
    i = i + 1

average = total / count
print("Column :", header[col_index])
print("Average:", average)
