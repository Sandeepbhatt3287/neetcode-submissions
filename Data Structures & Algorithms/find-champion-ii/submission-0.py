class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:

        indeg = [0] *n

        for u,v in edges:
            indeg[v] +=1
        
        champion = -1

        for team in range(n):
            if indeg[team]==0:
                if champion != -1:
                    return -1
                champion = team
        
        return champion