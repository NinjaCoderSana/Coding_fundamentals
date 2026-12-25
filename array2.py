arr = list(map(int,input().split())) 
largest = arr[0]
smallest = arr[0]
second_largest = float("-inf") #bcz Neg infinity is smaller than every finite number
second_smallest = float("inf")
for i in arr:
    if i > largest:
        second_largest = largest #whenever we find the new largest number, prev number automatically become second largest 
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i
    if i < smallest:
        second_smallest = smallest
        smallest = i
    elif i < second_smallest and i != smallest:
        second_smallest = i

print(f"2nd Largest: {second_largest}, 2nd Smallest: {second_smallest}")

