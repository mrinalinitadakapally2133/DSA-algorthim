#  3. finding second largest element in array
def second_largest(arr):
    first = second = 0

    for num in arr:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    return second if second !=0 else -1
arr =[10, 20, 4, 45, 99]
print(second_largest(arr))