A=[-5,3,3,4,5,2,8,-3,-7,4]
# time: O(n^2)
#space: O(1)
def buublesort(arr):
    n=len(arr)
    flag=True
    while flag:
        flag=False
        for i in range(1,n):
            if arr[i] < arr[i-1]:
                flag =True
                arr[i], arr[i-1] = arr[i-1], arr[i]
    return arr
print(buublesort(A))
    