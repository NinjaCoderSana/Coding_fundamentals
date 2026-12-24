mode = input()
text = input() #HELLO
k = int(input()) #3
res = ""

if mode == "DECODE":
    k = -k
for c in text:
    #new = chr((ord(c) + k))
    new = chr((ord(c) - ord('A') + k) % 26 + ord('A')) # it will handle z case also
    res = res + new

print(res)
