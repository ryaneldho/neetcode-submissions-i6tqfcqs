class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        ROWS, COLS = len(grid), len(grid[0])
        minDist = [[INF for _ in range(COLS)] for _ in range(ROWS)]
        
        def dfs(i, j, dist):
            if not (0 <= i < ROWS and 0 <= j < COLS):
                return
            
            if grid[i][j] == -1:
                return
            
            # remaining is just land cell
            if dist >= minDist[i][j]:
                return
            
            minDist[i][j] = dist
            dfs(i + 1, j, dist + 1)
            dfs(i - 1, j, dist + 1)
            dfs(i, j - 1, dist + 1)
            dfs(i, j + 1, dist + 1)
            return
        
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    dfs(i, j, 0)
        print(minDist)
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == INF:
                    grid[i][j] = minDist[i][j]
        
        
        