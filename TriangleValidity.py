a = int(input("A: "))
b = int(input("B: "))
c = int(input("C: "))

if (a + b > c) or (b + c > a) or (a + c > b):
    if (a == b == c):
        print("Valid - Equilateral")
    elif (a == b) or (b == c) or (c == a):
             print("Valid - Isosceles")
    else:
        print("Not a valid triangle")