n = int(input("Enter a number: "))
#sum of the digit 
total_sum = 0
temp = n # 18
while(n > 0):
    last_digit = n % 10
    total_sum = total_sum + last_digit # 9+1 = 9
    n = n // 10 

if temp % total_sum == 0:
    print("Harshad number")
else:
    print("Not Harshad number")