class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        s=[nums[p:q+1] for p in range(len(nums)) for q in range(p, len(nums))]
        return sum(max(x)/min(x) for x in s)