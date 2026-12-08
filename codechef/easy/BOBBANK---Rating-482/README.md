# BOBBANK - Rating 482

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-08T10:09:24.891Z  

```py
# cook your dish here
n = int(input())
for _ in range(n):
    x,y,z = map(int,input().split())
    a = (z-y)//x 
    print(a)
```

---

[View on CodeChef](https://www.codechef.com/problems/BOBBANK)