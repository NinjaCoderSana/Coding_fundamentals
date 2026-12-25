import math
def isPrime(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

arr = list(map(int,input().split()))
n = len(arr)
sum = 0
prime = []
for i in range(n):
    if isPrime(arr[i]) == True:
        prime.append(arr[i])
        sum = sum + arr[i]
print(f"Primes = {prime}, Sum = {sum}")