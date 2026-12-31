class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # return edges[0][edges[0][1] in edges[1]]

        e=edges[0]

        return e[0] if e[0] in edges[1] else e[1]