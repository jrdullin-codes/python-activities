words = [
    "Python", "Programming", "Code", "Computer",
    "Database", "Loop", "Dictionary", "Variable",
    "Function", "Algorithm"
]

# 1. Words with more than 6 characters
greater_than_6 = []
for word in words:
    if len(word) > 6:
        greater_than_6.append(word)
print(f"1. Greater Than 6 Letters: {greater_than_6}")

# 2. Words that start with P
starts_with_p = []
for word in words:
    if word.lower().startswith("p"):
        starts_with_p.append(word)
print(f"2. Words Starts With P: {starts_with_p}")

# 3. Count words that contain the letter a (uppercase or lowercase)
count_a = 0
for word in words:
    if "a" in word.lower():
        count_a += 1
print(f"3. Words contain the letter a: {count_a}")

# 4. Longest word (without using max())
longest = [words[0]]
for word in words:
    if len(word) > len(longest[0]):
        longest = [word]
print(f"4. Longest Word: {longest}")

# 5. Uppercase if length is greater than 5, otherwise lowercase
upper_words = []
lower_words = []
for word in words:
    if len(word) > 5:
        upper_words.append(word.upper())
    else:
        lower_words.append(word.lower())
print(f"5. Uppercase Words: {upper_words}")
print(f"   Lowercase Words: {lower_words}")

# 6. Count words that contain at least two vowels
vowels = "aeiou"
count_two_vowels = 0
for word in words:
    vowel_count = 0
    for letter in word.lower():
        if letter in vowels:
            vowel_count += 1
    if vowel_count >= 2:
        count_two_vowels += 1
print(f"6. Words contain at least two vowels: {count_two_vowels}")