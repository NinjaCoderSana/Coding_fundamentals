s = input("Enter a string: ")
vowels = "aeiou"
vowels_count = 0
consonant_count = 0
for ch in s:
    if ch == " ":
        continue # it skips the current iteration and move to the next iteration.
    if ch in vowels:
        vowels_count = vowels_count + 1
    else:
        consonant_count = consonant_count + 1
print(f"Vowels: {vowels_count}, Consonants: {consonant_count}")