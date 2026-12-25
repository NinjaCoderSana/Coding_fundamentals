arr = list(map(int,input().split())) #map(int,) -> applies int() to each element
#list() -> converts map object into list of interger - ex -[3, 7, 1, 9, 4]
max = arr[0]
min = arr[0]
sum = 0
for i in arr:
    if i > max:
        max = i
    if i < min:
        min = i
    sum = sum+i
    avg = sum / len(arr)
print(f"Max:{max}, Min:{min}, Sum: {sum}, Avg: {avg:.2f}")