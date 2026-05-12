#array opearations appened delete insert
print("Length of array:", len(arr))
arr.append(90)
print("array after append:", arr)
arr.insert(2, 25)
print("array after inserting:", arr)
arr.remove(30)
print("array after deleting:", arr)
arr.sort()
print("array after sorting:"< arr)
arr.sort(reverse=True)
print("array after sorting in descending order:", arr)
new_arr= sorted(arr)
print("new sorted array:", new_arr)
arr[5] = 60
print("array after updating:", arr)


# write a code to perform linear  search in an array and print the index value of the
# element if found and print if not found also
# arr= [1,2,3,4,5,6,7,8,9,10]
# elements= 5
# output= "Elements found at index 4"
# elemenst= 15
# output= "Elements not found"
arr= list(map(int,input("Enter the elements of the array separted by space:").split()))
int(input("Enter element to be searched"))
for i in arr:
     if i==key:
    print("Element found at index",arr.indes)
    break
else:
    print("element not found")


