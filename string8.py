s = input("Enter a string: ")
set_var = set()
res = ""

for ch in s:
    if ch in set_var:
        continue
    else:
        set_var.add(ch)
        res = res + ch
print(res)
