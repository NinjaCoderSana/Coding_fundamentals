
def gcd(a,b):
    while(b > 0):
        a, b = b, a%b
    return a

def lcm(a, b):
    gcd_res = gcd(a, b)
    lcm_res = a * b // gcd_res
    return lcm_res




n = int(input("Enter the number of elements in the array: "))
arr = list(map(int,(input("Enter array elements: ").split()))) # user input

result = arr[0]
for i in range(1, n):
    res = lcm(result,arr[i])
    result = res # we will have to update the value of result after every iteration
print(res)



