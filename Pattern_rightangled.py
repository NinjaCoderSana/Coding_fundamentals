n = int(input("Enter the number of rows: ")) #n = 5
for i in range(1, n + 1):
    for j in range(1, i+1):
        print("*", end=" ") #end tells not to move to next line after printing a star
    print() #print newline

