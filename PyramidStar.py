n = int(input("Enter the number of rows: ")) #n = 5
for i in range(1, n+1):
    for j in range(1, n - i + 1): #this inner loop is used for printing spaces
        print(" ", end="")
    for k in range(1, 2*i - 1 + 1): #this inner loop is used for printing stars
        print("*", end="")
    print()

    

