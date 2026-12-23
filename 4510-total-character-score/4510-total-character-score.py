class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        d=Counter(word)
        res=0
        for c,l in zip(chars,limits):
            res+=min(l,d[c])

        return res