# Create a list containing the following words:
words = [
    "Python", "Programming", "Code", "Computer",
    "Database", "Loop", "Dictionary", "Variable",
    "Function", "Algorithm"
    ]
# Using loops and conditional statements:
# 1. Display all words containing more than 6 characters.
# 2. Display all words that start with the letter P.
# 3. Count how many words contain the letter a (uppercase or lowercase).
# 4. Find the longest word without using max() to compare word lengths. You may use len() to determine each
# word's length.
# 5. Display all words in uppercase if their length is greater than 5; otherwise, display them in lowercase.
# 6. Count how many words contain at least two vowels.
upper = 0
lower = 0
for i in words:
    if i.lower():
        lower += 1
    else:
        upper += 1

# print(upper)
# print(lower)