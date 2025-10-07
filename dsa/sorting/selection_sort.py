A=[-5,3,3,4,5,2,8,-3,-7,4]
# time: O(n^2)
#space: O(1)
def selection_sort(arr):
    n=len(arr)
    for i in range(n):
        min_index=i
        for j in range(i+1, n):
            if arr[j] < arr[min_index]:
                arr[j], arr[min_index] = arr[min_index], arr[j]
    return arr
print(selection_sort(A))

