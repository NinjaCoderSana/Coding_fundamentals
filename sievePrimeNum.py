n = int(input())
primeList = []
for i in range(n+1):
    primeList.append(True) # all values are true
i = 2
while(i*i < n):
    if(primeList[i]) == True:
        for j in range(i*i, n+1, i):
            primeList[j] = False
    i = i+1
for i in range(2,n+1):
    if primeList[i] == True:
        print(i, end=" ")
