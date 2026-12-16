# cook your dish here
n, s = map(int, input().split())

extra = s - 3 * n
ans = extra - n

if ans < 0:
    ans = 0

print(ans)