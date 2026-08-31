
# Find frequency of the element

arr=[1, 1, 2, 2, 3, 1, 4, 4]
x = 1
count = 0
for i in range(len(arr)):
    if arr[i] == x:
        count +=1

print(count)

#Time Complexity : O(n)
#Space Complexity : O(1)