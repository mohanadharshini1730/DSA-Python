
# Find the first occurence of an element

arr=[1, 2, 2, 3, 4, 5]
target = 2
for i in range(len(arr)):
    if arr[i]==target:
        print("Element is found at ", i)
        break

#Time Complexity : O(n)
#Space Complexity : O(1)