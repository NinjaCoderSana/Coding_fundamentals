def fact(n):
    fact = 1 
    for i in range(1, n+1):
        fact = fact * i 
    return fact
def sumOfdigit(n):
    res = fact(n) # here we will get fact now we will calculate the sum of the fact number
    total_sum = 0
    temp = res
    while( temp > 0):
        last_digit = temp % 10 # extract the last digit
        total_sum = total_sum + last_digit
        temp = temp // 10
    return total_sum


n = int(input("Enter a number: "))
print(f"Factorial = {fact(n)}")
print(f"Sum of digits = {sumOfdigit(n)}")