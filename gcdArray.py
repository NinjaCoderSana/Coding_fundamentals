
def gcd(a,b):
    while(b > 0):
        a, b = b, a%b
    return a


n = int(input("Enter the number of elements in the array: "))
arr = list(map(int,(input("Enter array elements: ").split()))) # user input

result = arr[0]
for i in range(1, n):
    res = gcd(result,arr[i])
    result = res # we will have to update the value of result after every iteration
print(res)



