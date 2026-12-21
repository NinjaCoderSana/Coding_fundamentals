#Taken User input separted by space
a, b = input().split()
#converted to integer
a = int(a)
b = int(b)

# sum = a + b
# print("Sum =",sum)

# diff = a - b
# print("Diff =",diff)

# product = a * b
# print("Product =",product)

# Quotient = a // b
# print("Quotient =",Quotient)

# we use f string when we want to insert variables
print(f"sum = {a+b}, diff = {a-b}, product = {a*b}, quotient = {a // b}")

# Swap with temporary variables -> a = 10, b = 3
temp = a #temp = 10
a = b # a = 3
b = temp # b = 10

print(f"Swap with temp : A = {a}, B = {b}")

#Swap without temp -> a = 10, b = 3
a = a + b # a = 13
b = a - b # b = 10
a = a - b # a = 3
print(f"Swap without temp : A = {a}, B = {b}")



