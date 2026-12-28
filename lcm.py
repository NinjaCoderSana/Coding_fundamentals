def gcd(a,b):
    while(b > 0):
        a,b = b, a % b
    return a

def lcm(a,b):
    gcd_res = gcd(a,b) # we will get gcd(a,b)
    lcm_res = a * b // gcd_res
    return lcm_res

a = int(input("Enter A: "))
b = int(input("Enter B: "))

print(lcm(a, b))