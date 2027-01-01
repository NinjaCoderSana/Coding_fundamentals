n = int(input("Enter a number: "))
total_sum = 0
for i in range(1, n +1):
    res = i * (n//i)
    total_sum = total_sum + res
print(total_sum)