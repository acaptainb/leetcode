a=int(input())
n=[]
b=a
while a>1:
    if a%2==0:
        a= a//2
    else:
        a= a*3+1
    n.append(a)
print(b,*n)