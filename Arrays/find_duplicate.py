
# Find the duplicate element in an array

arr = [1, 2, 3, 3, 4, 5]
seen = set()
for i in arr:
    if i in seen:
        print(i)
        break
    seen.add(i)


#Time Complexity : O(n)
#Space Complexity : O(n)