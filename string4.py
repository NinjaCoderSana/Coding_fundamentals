a = input("A= ")
b = input("B= ")

res = sorted(a)
res2 = sorted(b)

if len(a) != len(b):
    print("Not Anagrams")
if res == res2:
    print("Anagrams")
else:
    print("Not Anagrams")

