n = int(input("Enter the number of rows: ")) #n = 5
sum = 0
for i in range(1, n+1):
    for j in range(1, i+1):
        sum = sum+1 #increment by 1
        print(sum, end=" ")
    print()