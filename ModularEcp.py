b, exp, m = map(int, input().split()) 
if exp == 0:
        res = 1
elif exp % 2 == 0:
        res = (b ** (exp // 2)) ** 2
else:
        res = b * b ** (exp-1)
print(res % m)