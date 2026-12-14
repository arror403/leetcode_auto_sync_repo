class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        def is_prime(x):
            if x < 2:
                return False
            for i in range(2, int(x ** 0.5) + 1):
                if x % i == 0:
                    return False
            return True

        n = len(nums)
        res = [1] * n
        for i in range(n):
            for j in range(i):
                if is_prime(i - j):
                    res[i] = max(res[i], res[j] + 1)

        return max(res)