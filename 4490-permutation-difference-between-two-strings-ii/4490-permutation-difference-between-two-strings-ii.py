class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        ds=defaultdict(list)
        dt=defaultdict(list)
        for i,c in enumerate(s): ds[c].append(i)
        for i,c in enumerate(t): dt[c].append(i)
        res=0
        for c in set(s):
            for a,b in zip(ds[c], dt[c]):
                res+=abs(b-a)

        return res