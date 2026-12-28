#Taken user input
a , op , b = input().split()
a = int(a)
b = int(b)

if op == "+":
    print(f"{a + b}")
elif op == "/":
    if(b == 0):
        print("Error: Division by zero")
    else:
        print(f"{a / b}")
elif op == "%":
    print(f"{a % b}")

elif op == "-":
    print(f"{a - b}")
else:
    print("Invalid operator")

    