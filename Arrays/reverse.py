
#Reverse an array using SLICING

arr1 = [1,2,3,4,5]
print (arr1[::-1])

#Time Complexity : O(n)
#Space Complexity : O(n)




#Reverse an array using reverse()

arr2= [6,7,8,9,10]
arr2.reverse()
print(arr2)

#Time Complexity : O(n)
#Space Complexity : O(1)




#Reverse an array using TWO POINTERS

arr3= [11, 12, 13, 14, 15]
left = 0
right = len(arr3)-1
while left < right:
    arr3[left], arr3[right] = arr3[right], arr3[left]
    left +=1
    right -=1
print(arr3)


#Time Complexity : O(n)
#Space Complexity : O(1)