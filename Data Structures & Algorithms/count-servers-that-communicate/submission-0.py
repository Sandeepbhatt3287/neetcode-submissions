class Solution:
    def countServers(self, grid: List[List[int]]) -> int:
        
        rows = len(grid)
        cols = len(grid[0])

        # how many servers sit in each row and in each column
        row_count = [0] * rows
        col_count = [0] * cols

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    row_count[r] += 1
                    col_count[c] += 1

        res = 0

        # a server can talk to someone if it shares its row or column with another
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    if row_count[r] > 1 or col_count[c] > 1:
                        res += 1

        return res