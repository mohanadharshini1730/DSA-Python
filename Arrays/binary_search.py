
# Binary Search

arr = [1, 2, 3, 4, 5, 6]
target = 4
left = 0
right = len(arr)-1
while left <= right:
    mid = (left+right)//2
    if arr[mid]==target:
        print("Element Found")
        break
    elif arr[mid]>target:
        right = mid-1
    elif arr[mid]< target:
        left = mid+1
    else:
        print ("Not Found")

#Time Complexity : O(log n)
#Space Complexity : O(1)