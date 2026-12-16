# Power of Three

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer `n`, return *`true` if it is a power of three. Otherwise, return `false`*.

An integer `n` is a power of three, if there exists an integer `x` such that `n == 3x`.

 

Original
Python3
 **Example 1:** 

```
Input: n = 27
Output: true
Explanation: 27 = 33

```

 **Example 2:** 

```
Input: n = 0
Output: false
Explanation: There is no x where 3x = 0.

```

 **Example 3:** 

```
Input: n = -1
Output: false
Explanation: There is no x where 3x = (-1).

```

 

 **Constraints:** 

- `-231 <= n <= 231 - 1`

 

 **Follow up:** Could you solve it without loops/recursion?

## Solution

**Language:** Python  
**Runtime:** 59 ms (beats 5.32%)  
**Memory:** 19.2 MB (beats 57.81%)  
**Submitted:** 2026-12-16T06:09:12.270Z  

```py
class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        for i in range(30):
            a = 3 ** i
            if a == n:
                return True
        return False
```

---

[View on LeetCode](https://leetcode.com/problems/power-of-three/)