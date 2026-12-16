class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:


        if not grid:
            return -1
        
        dir = [[0,1],[0,-1],[1,0],[-1,0]]
        row , col = len(grid) , len(grid[0])

        q = deque()
        visit = set()
        fresh = 0
        time = 0

        for i in range(row):
            for j in range(col):

                if grid[i][j] == 1:
                    fresh +=1
                if grid[i][j] == 2:
                    q.append((i,j))


        while q and fresh >0:

            length = len(q)

            for i in range(length):
                r,c = q.popleft()

                for dr, dc in dir:
                    r1, c1 = r+dr , c + dc

                    if r1 in range(row) and c1 in range(col) and grid[r1][c1] ==1 :
                        grid[r1][c1] =2
                        q.append((r1,c1))
                        fresh -=1
            time +=1
        
        if fresh == 0:
            return time
        else:
            return -1


