arr = list(map(int,input().split()))
start = 0
end = len(arr) - 1 #bcz array starts from 0
while(start < end):
    #swap
    temp = arr[start]
    arr[start] = arr[end]
    arr[end] = temp
    start += 1
    end -= 1

print(arr)
