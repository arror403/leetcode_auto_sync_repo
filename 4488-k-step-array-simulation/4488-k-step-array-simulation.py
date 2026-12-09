class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        updated=nums[:]

        for _ in range(k):
            if nums[0] <= nums[1]:
                updated[0]-=1

            for i in range(1, len(nums)-1):
                if nums[i] > nums[i-1]:
                    updated[i]+=1
                if nums[i] <= nums[i+1]:
                    updated[i]-=1

            if nums[-1]>nums[-2]:
                updated[-1]+=1
            
            nums=updated[:]


        return nums