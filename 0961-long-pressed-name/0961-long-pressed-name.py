class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        nm=[(k, len(list(g))) for k,g in groupby(name)]
        t=[(k, len(list(g))) for k,g in groupby(typed)]
        
        if len(nm)!=len(t): return False

        return all(a[0]==b[0] and a[1]<=b[1] for a,b in zip(nm, t))