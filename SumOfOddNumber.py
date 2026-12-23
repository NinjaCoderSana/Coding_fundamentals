a = int(input("Enter A:"))
b = int(input("Enter B:"))

sum = 0
for i in range(a, b+1):
    if i % 2 == 1:
        sum = sum + i
print(sum)