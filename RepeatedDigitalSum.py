n = int(input("Enter any digit: "))
temp = n
while(n >= 10): #run until we will get single digit
    total_sum = 0
    while(n > 0):
     last_digit = n % 10
     total_sum = total_sum + last_digit
     n = n // 10 # n becomes 0
    n = total_sum # 6
     
print(f"Loop : {n}")


