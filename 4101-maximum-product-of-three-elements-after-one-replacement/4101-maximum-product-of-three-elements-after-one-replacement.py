class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums=sorted([abs(x) for x in nums])
        return nums[-1]*nums[-2]*100000