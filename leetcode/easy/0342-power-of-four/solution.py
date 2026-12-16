class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        for i in range(100):
            a = 4**i
            if a == n:
                return True
        return False