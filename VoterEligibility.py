age, c, d = input().split()
age = int(age)
c = int(c)
d = int(d)
if age > 18 and c == 1 and d == 0:
    print("Eligible")
elif age < 18:
    print("Not Eligible - Too young")
else:
    print("Not Eligible - Disqualified")

