# cook your dish here
n = int(input())
for _ in range(n):
    a,b,c,d = map(int,input().split())
    x = b-c
    y = a +(x)*d 
    print(y)