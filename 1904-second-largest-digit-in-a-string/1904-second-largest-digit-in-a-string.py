class Solution:
    def secondHighest(self, s: str) -> int:
        d = sorted({c for c in s if c.isdigit()})
        return int(d[-2]) if len(d) >= 2 else -1