
#Find the smallest element in the array

def find_smallest(arr):
    smallest = arr[0]
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
    return smallest

arr=[1,2,3,4,5]
print(find_smallest(arr))

#Time Complexity : O(n)
#Space Complexity : O(1)