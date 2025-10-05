n=int(input())
a=list(map(int,input().split()))
number = []
for i in range(1,n):
    if a[i]>=a[i-1]:
        pass
    else:
        number.append(a[i-1] - a[i])
        a[i]=a[i-1]
print(sum(number))