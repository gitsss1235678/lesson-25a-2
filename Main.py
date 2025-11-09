# Shell sort in python
A = [10, 35, 2, 23, 32, 3, 29, 5, 26, 14, 32, 26, 40, 4, 7, 13, 30, 27, 20, 21, 38, 9, 33, 22, 1, 6, 12, 8, 36, 15, 11, 28, 34, 16, 17, 31, 25, 39, 18, 24, 37, 19]
# initializing n
n = len(A)

# Rearrange elements at each n/2, n/4, ... intervals
interval = n//2

while interval > 0:
    for i in range(interval, n):
        temp = A[i]
        j = i
        while j >= interval and A[j - interval] > temp:
            A[j] = A[j - interval]
            j -= interval

        A[j] = temp
    interval //= 2

# driver Code
print("Sorted Array:")
print(A)