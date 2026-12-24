s = input("Enter a string: ")
rev_string = ""
for ch in s:
    rev_string = ch + rev_string

print(f"Manual: {rev_string}")

#Built-in
res = s[::-1]
print(f"Built-in {[res]}")
