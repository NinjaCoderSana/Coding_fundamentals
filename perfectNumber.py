def is_perfect_number(n):
    total_sum = 0
    for i in range(1,n // 2 + 1): #bcz a proper division cannot be greater than n / 2
        if n % i == 0:
            total_sum = total_sum + i
    return total_sum

n = int(input("Enter a number: "))
if is_perfect_number(n) == n:
    print("Perfect Number")
else:
    print("Not a Perfect Number")
