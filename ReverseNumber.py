n = int(input("Enter any digit:"))
rev = 0
while(n > 0):
    last_digit = n % 10 #extract the last digit
    rev = rev * 10 + last_digit
    n = n // 10
print(f"Reverse = {rev}")
