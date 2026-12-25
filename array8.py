arr = list(map(int,input().split()))
n = len(arr)
x = int(input())
y = int(input())

actual_sum = 0
actual_sqr_sum = 0

#Expected sum
expected_sum = n * (n + 1) // 2
# expected sum of squares
expected_square_sum = n * (n + 1) * (2 * n + 1) // 6

#calculate actual sum
for i in arr:
    actual_sum = actual_sum + i
    actual_sqr_sum = actual_sqr_sum + i ** 2

diff = expected_sum - actual_sum # x - y = 1
diff_sqr = expected_square_sum - actual_sqr_sum #x2 - y2 = 5
#Incomplete----



