class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        
        dir = [[0,1],[1,0],[-1,0],[0,-1]]
        row , col = len(grid) , len(grid[0])

        q = deque()
        fresh = 0
        time =0

        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1:
                    fresh +=1
                if grid[i][j] == 2:
                    q.append((i,j))
        

        while q and fresh> 0:
            for i in range(len(q)):
                r , c = q.popleft()
                for dr , dc in dir:
                    r1, c1 = dr + r , dc + c

                    if r1 in range(row) and c1 in range(col) and grid[r1][c1] == 1:
                        fresh -=1
                        q.append((r1,c1))
                        grid[r1][c1] = 2
            
            time +=1
        

        return time if fresh == 0 else -1