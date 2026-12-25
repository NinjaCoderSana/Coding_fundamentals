arr1 = list(map(int,input().split()))
arr2 = list(map(int,input().split()))

n = len(arr1)
m = len(arr2)

i = 0
j = 0
result = []

while(i < n and j < m):
    if arr1[i] < arr2[j]:
        result.append(arr1[i])
        i = i+1
    else:
        result.append(arr2[j])
        j = j + 1
# Append remaining elements of arr1
while i < n:
    result.append(arr1[i])
    i = i + 1

# remaining elements of arr2
while j < m:
    result.append(arr2[j])
    j = j+1
print(result)


