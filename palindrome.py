n = int(input("Enter a number: ")) #n = 1221
rev = 0
temp = n # temporary variable to hold the original value of n
while(n > 0):
    last_digit = n % 10 # extract last digit
    rev = rev * 10 + last_digit
    n = n // 10

if(temp == rev):
    print("Palindrome")
else:
    print("Not a Palindrome")
