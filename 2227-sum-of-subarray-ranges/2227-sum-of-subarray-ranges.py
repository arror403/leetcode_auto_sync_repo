class Solution:
    def subArrayRanges(self, n: List[int]) -> int:
        def sum_subarray_comp(n, comp):
            res = 0
            s = []
            for i in range(len(n) + 1):
                while s and (i == len(n) or comp(n[s[-1]], n[i])):
                    j = s.pop()
                    k = s[-1] if s else -1
                    res += (i - j) * (j - k) * n[j]
                s.append(i)
            return res

        return (sum_subarray_comp(n, lambda a, b: a < b)     # max sum
                - sum_subarray_comp(n, lambda a, b: a > b))  # min sum