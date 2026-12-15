class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        # rewrite previous version by Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS, CUDA13, llama.cpp
        r, c = len(land), len(land[0])
        res=[]

        for i in range(r):
            for j in range(c):
                if land[i][j]==1 and (j==0 or land[i][j-1]==0) and (i==0 or land[i-1][j]==0):
                    br, bc = i, j
                    land[i][j] = 2  # mark visited in-place
                    stack = [(i, j)]
                    while stack:
                        x, y = stack.pop()
                        br, bc = max(br, x), max(bc, y)
                        for nx, ny in ((x+1, y), (x, y+1)):
                            if nx < r and ny < c and land[nx][ny] == 1:
                                land[nx][ny] = 2
                                stack.append((nx, ny))
                    res.append([i, j, br, bc])


        return res