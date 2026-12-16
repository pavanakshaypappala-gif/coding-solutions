class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        for i in range(30):
            a = 3 ** i
            if a == n:
                return True
        return False