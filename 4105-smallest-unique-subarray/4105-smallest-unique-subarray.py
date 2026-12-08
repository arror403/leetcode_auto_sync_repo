class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
    
        # test using Qwen4-35B-A3B 261208

        n = len(nums)
        MOD = (1 << 61) - 1                 # big prime -> collisions essentially impossible
        base = randrange(1 << 20, 1 << 40)  # random base, defeats adversarial tests

        # prefix hashes: P[i] = hash(nums[:i])
        P = [0] * (n + 1)
        for i, x in enumerate(nums):
            P[i + 1] = (P[i] * base + x) % MOD

        pw = [1] * (n + 1)
        for i in range(1, n + 1):
            pw[i] = pw[i - 1] * base % MOD

        def unique_exists(L: int) -> bool:
            """True iff some window of length L occurs exactly once."""
            p = pw[L]
            hs = [(P[i + L] - p * P[i]) % MOD for i in range(n - L + 1)]
            return min(Counter(hs).values()) == 1

        lo, hi = 1, n # check(n) is always True (whole array)
        while lo < hi:
            mid = (lo + hi) // 2
            if unique_exists(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo