class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={nums[i]:i for i in range(len(nums))}

        for a,b in operations:
            p=d[a]
            nums[p]=b
            d[b]=p

        return nums