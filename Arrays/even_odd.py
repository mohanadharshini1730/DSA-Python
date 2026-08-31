
#Count even and odd numbers

arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
even = 0
odd = 0
for i in arr:
    if i % 2 == 0:
        even +=1
    else:
        odd +=1

print(even)
print(odd)

#Time Complexity : O(n)
#Space Complexity : O(1)