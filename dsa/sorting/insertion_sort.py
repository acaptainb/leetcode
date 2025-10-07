A=[-5,3,3,4,5,2,8,-3,-7,4]
# time: O(n^2)
#space: O(1)
def insertion_sort(arr):
    n=len(arr)
    for i in range(1,n):
        for j in range(i,0,-1):
                    if arr[j-1] > arr[j]:
                        arr[j], arr[j-1] = arr[j-1], arr[j]
                    else:
                        break
    return arr
print(insertion_sort(A))

            