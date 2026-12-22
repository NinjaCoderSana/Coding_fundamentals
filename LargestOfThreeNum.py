a,b,c = input().split()
a = int(a)
b = int(b)
c = int(c)
if (a > b and a > c):
    print(f"Largest = {a}")
elif (b > a and b > c):
    print(f"Largest = {b}")
else:
    print(f"Largest = {c}")

# Login -> a > (b, c)
#          b > (a, c)         
#          c > (a, b)