t, scale = input().split() #split-> seperate the values using spaces
t = int(t)

if scale == "C":
    F = (t * 9/5) + 32
    K = t + 273.15
    print(f"F = {F}", f"K = {K}")
elif scale == "F":
    C = (t-32) * 5/9
    K = C + 273.15
    print(f"C = {C}", f"K = {K}")
else:
    C = t - 273.15
    F = (C * 9/5) + 32
    print(f"C={C}, F={F}")




    


        