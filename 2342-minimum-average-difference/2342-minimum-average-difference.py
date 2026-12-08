class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        t=list(accumulate(nums))
        s=sum(nums)
        L=len(nums)
        res_d=inf
        res_i=0

        for i in range(L):
            # print(t[i], s-t[i])
            a=t[i]//(i+1)
            b=((s-t[i])//(L-i-1) if i!=L-1 else 0)
            # print(i, a, b)
            diff=abs(a-b)
            if diff<res_d:
                res_d=diff
                res_i=i


        return res_i