
# Move all zeroes to the end

arr = [1, 0, 2, 0, 3, 4, 0, 5]
j = 0
for i in range(len(arr)):
    if arr[i] != 0:
        arr[j], arr[i] = arr[i], arr[j]
        j+=1

print(arr)

#Time Complexity : O(n)
#Space Complexity : O(1)