class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        res=0
        for c,l in zip(chars,limits):
            cnt=word.count(c)
            res+=cnt if cnt<l else l

        return res