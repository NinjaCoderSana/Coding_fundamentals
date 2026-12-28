n = int(input("Enter any number:"))
fact = 1
for i in range(1, n+1):
    fact = fact * i
print(f"{n}! = {fact}")

#Smallest factor > 1

#n = int(input("Enter any number: "))

#Handling special scenarios -
if n < 2:
    print("None")
else:
    i = 2
    while(i <= n):
        if(n % i == 0):
            break
        else:
            i=i+1
    print(f"Smallest factor > 1 = {i}")
    if i == n:
        print(f"{n} is a prime number")
    else:
        print(f"{n} is not a prime number")

   