
# Left rotate array by 1

arr = [1, 2, 3, 4, 5]
first = arr[0]
for i in range(1, len(arr)):
    arr[i-1] = arr[i]

arr[-1] = first
print(arr)

#Time Complexity : O(n)
#Space Complexity : O(1)