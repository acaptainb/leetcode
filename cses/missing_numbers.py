n=int(input())
a=list(map(int,input().split()))
# a=[2 ,8, 10, 6, 5, 1, 3, 7, 4]
atotal= 0
total=0
for i in range(n+1):
    # 1,2,3,4,5,6,7,8,9,10
    total+=i

atotal=sum(a)
print(total-atotal)
