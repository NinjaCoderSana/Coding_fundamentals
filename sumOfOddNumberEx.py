a = int(input("Enter A:")) # a = 1 ,b = 10
b = int(input("Enter B:"))
total_sum = 0
if a > b: #to handle negative scenarios, suppose if we take input a = -3 and b = -7, in this case without loop will go in that manner -3, -2, -1, as -3 is > -7 so first we need to check if a > b then we need to swap those values
    temp = a
    a = b
    b = temp
for i in range(a, b+1 ):  #1 to 10 # it should be -ve to +ve if it is not we need to swap the values 
    if i % 2 == 1:
        total_sum = total_sum + i
print(f"Total sum = {total_sum}")      

