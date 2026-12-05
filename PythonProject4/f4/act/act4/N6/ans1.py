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
# count = 0
# for i in words:
#     vowels = 0
#     for j in i.lower():
#         if j in "aeiou":
#             vowels += 1
#     if vowels >=2:
#         count += 1
#
# print(count)
vowel_list = ["a", "e", "i", "o", "u"]
count = 0
for x in words:
    vowel = 0
    for y in x.lower():
        if y in vowel_list:
            vowel += 1
    if vowel >= 2:
        count +=1

# print(count)