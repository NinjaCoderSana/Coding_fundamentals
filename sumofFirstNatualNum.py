n = int(input("Enter any number:"))
total_sum = 0
for i in range(1, n+1):
    total_sum = total_sum + i

print(f"For Loop : {total_sum}")

#Using while loop
i = 1
total_sum = 0
while i <= n:
    total_sum = total_sum + i
    i = i + 1

print(f"While Loop : {total_sum}")

#Using formula

print(f"Formula: {n * (n + 1) // 2}")