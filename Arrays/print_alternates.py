def get_alternates(arr):
    for i in range(0, len(arr),2):
        print(arr[i])

arr = [1, 2, 3, 4, 5, 6, 7]
get_alternates(arr)

#Time Complexity : O(n)
#Space Complexity : O(1)




#Print alternates by creating  a new list

def get_alternate(arr):
    alternate = []
    for i in range (0, len(arr), 2):
        alternate.append(arr[i])
    print(alternate)

arr = [11, 12, 13, 14, 15]
get_alternate(arr)


#Time Complexity : O(n)
#Space Complexity : O(n)




#Print alternates using SLICING
arr = [1, 2, 3, 4, 5]
print(arr[::2])

#Time Complexity : O(n)
#Space Complexity : O(n)