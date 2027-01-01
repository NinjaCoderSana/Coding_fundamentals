def gcd(a, b):
    while(b> 0):
        a,b = b, a % b
    return a


n = int(input("Enter a number: "))
for i in range(1, n+1):
    res = gcd(i,n)
    if res == 1:
        print(i, end=" ")
    
    