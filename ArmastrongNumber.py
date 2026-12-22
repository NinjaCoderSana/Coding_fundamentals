n = int(input("Enter a number: "))
count = 0
temp = n 
total_sum = 0
#calculate the number of digits
while(n > 0):
    count = count+1
    n = n // 10 #after calulating count n becomes zero, that's why we need to restore the value of n as we are holding n into temp variable so we can use this
n = temp

while(n > 0):
    last_digit = n % 10
    power_count = last_digit ** count
    total_sum = total_sum + power_count
    n = n // 10

if(temp == total_sum):
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")

