import math
def isPrimeNum(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n)+1): #n = 7, so loop runs from 2 to 3
        if n  % i == 0:
            return False
    return True   

a = int(input("Enter A:"))
b = int(input("Enter B:"))

prime = False
for i in range(a, b+1):
    if isPrimeNum(i):
        print(i)
        prime = True

if prime == False:
    print("None")
            
        
        
