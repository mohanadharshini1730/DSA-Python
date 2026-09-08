
# Find the missing element in the array


arr = [1, 2, 3, 5]
n = 5

sum = n*(n+1) // 2

for i in arr:
    sum -=i

print(sum)

#Time Complexity : O(n)
#Space Complexity : O(1)