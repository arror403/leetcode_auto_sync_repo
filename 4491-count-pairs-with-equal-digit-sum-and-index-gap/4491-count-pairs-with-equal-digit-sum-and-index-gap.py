class Solution:
    def countPairs(self, nums: list[int], diff: int) -> int:
        res=0
        cnt=defaultdict(int)
        ds=[]

        for i,x in enumerate(nums):
            s=0
            while x:
                s+=x%10
                x//=10
            ds.append(s)

            if i>=diff: # index i-diff becomes eligible as a partner
                cnt[ds[i-diff]]+=1

            res+=cnt[s] # count partners already eligible with this sum


        return res