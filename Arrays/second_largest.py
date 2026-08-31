
#Find second largest element in the array

def find_second_largest(arr):
    largest = arr[0]
    second_largest = arr[1]
    for i in range(2, len(arr)):
        if arr[i] > largest:
            second_largest = largest
            largest = arr[i]
        if arr[i] > second_largest and arr[i] < largest:
            second_largest = arr[i]
    return second_largest

arr = [1,2,3,4,5]
print(find_second_largest(arr))

#Time Complexity : O(n)
#Space Complexity : O(1)