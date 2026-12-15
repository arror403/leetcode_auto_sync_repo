class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        # rewrite previous version by Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS, CUDA13, llama.cpp
        m, n = len(land), len(land[0])
        res = []
        for i in range(m):
            row = land[i]
            prev = land[i - 1] if i else None
            for j in range(n):
                if row[j] and (not j or not row[j - 1]) and (not prev or not prev[j]):
                    x = i
                    while x < m and land[x][j]:
                        x += 1
                    y = j
                    while y < n and row[y]:
                        y += 1
                    res.append([i, j, x - 1, y - 1])
        return res