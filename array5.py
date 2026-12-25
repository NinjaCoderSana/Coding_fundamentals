def rev(arr, start, end):
    while(start <end):
        temp = arr[start]
        arr[start] = arr[end]
        arr[end] = temp
        start += 1
        end -= 1


arr = list(map(int,input().split()))
k = int(input())
n = len(arr)

if k > n: 
    k = k % n
rev(arr,0,n-1) # reverse enitre elements
rev(arr, 0, k-1) #reverse k elements
rev(arr, k, n-1) #reverse remaining elements
print(arr)

