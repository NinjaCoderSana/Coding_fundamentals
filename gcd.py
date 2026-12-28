def gcd(a,b):
    while(b > 0): # 18>0
        a,b = b, a % b # 18, 48%18 = 12 so now a and b values updated that's why a = 18, b = 12 and again while loop executes as b = 12 > 0 so like that a and values will chnaged till b values becomes 0 and will return a
    return a

a = int(input("Enter A: ")) #48
b = int(input("Enter B: ")) #18

print(gcd(a, b))


