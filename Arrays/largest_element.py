
#Find the largest element in the array

def find_largest(arr):
    largest = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > largest:
            largest = arr[i]
    return largest

arr=[1,2,3,4,5]
print(find_largest(arr))

#Time Complexity : O(n)
#Space Complexity : O(1)