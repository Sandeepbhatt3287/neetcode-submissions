class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        row , col = len(heights) ,len(heights[0])

        res = []
        pac , alt = set() , set()

        def dfs(r,c, visit, previous):
            
            if (r,c) in visit or r >= row or r<0 or c >= col or c < 0 or heights[r][c] < previous:
                return
            

            visit.add((r,c))

            dfs(r+1,c,visit, heights[r][c])
            dfs(r-1,c,visit, heights[r][c])
            dfs(r,c+1,visit , heights[r][c])
            dfs(r,c-1 , visit, heights[r][c])

        
        for a in range(col):
            dfs(0,a,pac,heights[0][a])
            dfs(row -1 ,a , alt ,heights[row-1][a])
        

        for b in range(row):
            dfs(b,0,pac,heights[b][0])
            dfs(b, col -1 , alt , heights[b][col-1])

        for i in range(row):
            for j in range(col):
                if (i,j) in pac and (i,j) in alt:
                    res.append([i,j])
        
        return res
