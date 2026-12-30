# cook your dish here
n = int(input())
for _ in range(n):
    x,y = map(int,input().split())
    a = list(map(int,input().split()))
    d = y -sum(a)
    
    if a.count(d) == 1:
        print("YES")
    else:
        print("NO")