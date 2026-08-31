
# Right rotate array by 1

arr = [1, 2, 3, 4, 5]
last = arr[-1]
for i in range(len(arr)-1, -1, -1):
    arr[i]=arr[i-1]

arr[0]=last
print(arr)

#Time Complexity : O(n)
#Space Complexity : O(1)