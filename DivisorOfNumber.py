import math
small_div = []
large_div = []
n = int(input("Enter a number: "))
for i in range(1, math.isqrt(n) + 1):
    if n % i == 0:
        small_div.append(i)
        paired_div = n // i
        if i != paired_div:
            large_div.append(paired_div)

large_div.reverse() #it will give result in asc order
result = small_div + large_div
print(result)    
    
    