class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        s = {}
        for i,x in enumerate(nums):
            a = target- x
            if a in s:
                return (s[a],i)
            s[x] = i  