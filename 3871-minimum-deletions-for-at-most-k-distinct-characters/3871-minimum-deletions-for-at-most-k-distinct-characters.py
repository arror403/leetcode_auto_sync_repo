class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d=sorted([f for f in Counter(s).values()])
        L=len(d)
        d=deque(d)
        res=0

        while L>k:
            c=d.popleft()
            L-=1
            res+=c


        return res