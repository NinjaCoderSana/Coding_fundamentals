s = input("Enter a string: ")
count = 1
res = ""
#main logic -> to compare current char with prev, it is same or not based on that we will count the char
for i in range(1,len(s)):
    if s[i] == s[i-1]:
        count = count + 1
        res = res + s[i-1] + str(count)
       
print(res)
