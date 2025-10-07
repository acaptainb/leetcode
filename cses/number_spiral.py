a=int(input())

inputs = []
for i in range(a):
    y,x = map(int,input().split())
    inputs.append((y,x))

for y, x in inputs:
    n = max(y, x)
    results = 0

    if n % 2 == 0:
        results = n**2 - (x - 1) - (n - y)
    else:
        results = n**2 - (y - 1) - (n - x)

    print(results)
