print("\n--- Practical 13: Word Count from Text File ---")

# Create a sample file
file = open("sample.txt", "w")
file.write("Python is a great programming language. Python is easy to learn.")
file.close()

# Read and count words manually
file    = open("sample.txt", "r")
content = file.read()
file.close()

word_count = 0
word       = ""
i = 0
while i < len(content):
    ch = content[i]
    if ch != " " and ch != "\n" and ch != "\t" and ch != ".":
        word = word + ch
    else:
        if word != "":
            word_count = word_count + 1
            word = ""
    i = i + 1

if word != "":
    word_count = word_count + 1

print("Total words in file:", word_count)