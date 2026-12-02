from cinde_folder.Activity.ActivityFour import Answer as ans4

with open("cinde_answer.txt", "w") as f:
    f.write(f"1. Greater Than 6 Letters: {ans4.greater_than_6}\n")
    f.write(f"2. Words Starts With P: {ans4.starts_with_p}\n")
    f.write(f"3. Words contain the letter a: {ans4.count_a}\n")
    f.write(f"4. Longest Word: {ans4.longest}\n")
    f.write(f"5. Uppercase Words: {ans4.upper_words}\n")
    f.write(f"   Lowercase Words: {ans4.lower_words}\n")
    f.write(f"6. Words contain at least two vowels: {ans4.count_two_vowels}")

    with open("cinde_answer.txt") as f:
        print(f.read())