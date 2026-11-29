class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s=set(nums)
        for x in s:
            if int(str(x)[::-1]) not in s:
                return x

        return -1