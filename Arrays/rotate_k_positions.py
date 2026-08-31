
# Rotate array by K positions

arr = [1, 2, 3, 4, 5, 6]
k = 2

k= k%len(arr)

arr[:k]=reversed(arr[:k])
arr[k:]=reversed(arr[k:])

arr.reverse()
print(arr)

#Time Complexity : O(n)
#Space Complexity : O(1)