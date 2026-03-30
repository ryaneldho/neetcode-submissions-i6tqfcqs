class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # DFS from each treasure, but inefficient.
        # INF = 2147483647
        # ROWS, COLS = len(grid), len(grid[0])
        # minDist = [[INF for _ in range(COLS)] for _ in range(ROWS)]
        
        # def dfs(i, j, dist):
        #     if not (0 <= i < ROWS and 0 <= j < COLS):
        #         return
            
        #     if grid[i][j] == -1:
        #         return
            
        #     # remaining is just land cell
        #     if dist >= minDist[i][j]:
        #         return
            
        #     minDist[i][j] = dist
        #     dfs(i + 1, j, dist + 1)
        #     dfs(i - 1, j, dist + 1)
        #     dfs(i, j - 1, dist + 1)
        #     dfs(i, j + 1, dist + 1)
        #     return
        
        # for i in range(ROWS):
        #     for j in range(COLS):
        #         if grid[i][j] == 0:
        #             dfs(i, j, 0)
        # print(minDist)
        # for i in range(ROWS):
        #     for j in range(COLS):
        #         if grid[i][j] == INF:
        #             grid[i][j] = minDist[i][j]


        # Multi-source BFS
        # q = deque()
        # visit = set() # (i, j). also prevents us from overwriting any shorter paths with longer paths
        # INF = 2147483647
        # ROWS, COLS = len(grid), len(grid[0])
        # for i in range(ROWS):
        #     for j in range(COLS):
        #         if grid[i][j] == 0:
        #             q.append((i, j))
        #             visit.add((i, j))
        # def addToQueue(i, j):
        #     if not (0 <= i < ROWS and 0 <= j < COLS):
        #         return

        #     if (i, j) in visit or grid[i][j] == -1:
        #         return
            
        #     visit.add((i, j))
        #     q.append((i, j))
        # dist = 0
        # while q:
        #     for _ in range(len(q)):
        #         i, j = q.popleft()
        #         grid[i][j] = dist
        #         addToQueue(i - 1, j)
        #         addToQueue(i + 1, j)
        #         addToQueue(i, j -1 )
        #         addToQueue(i, j + 1)
        #     dist += 1

        # 12.23.25
        INF = 2147483647
        seen = set()
        q = deque()
        R, C = len(grid), len(grid[0])
        for i in range(R): # add everything that is a treasure to queue
            for j in range(C):
                if grid[i][j] == 0:
                    seen.add((i, j))
                    q.append((i, j))
        
        def addToQueue(i, j):
            if 0 <= i < R and 0 <= j < C and (i, j) not in seen and grid[i][j] == INF: # only add 
                seen.add((i, j))
                q.append((i, j))


        dist = 0
        while q: # starting from each treasure, add 
            for _ in range(len(q)):
                i, j = q.popleft()
                grid[i][j] = dist
                addToQueue(i-1, j)
                addToQueue(i+1, j)
                addToQueue(i, j-1)
                addToQueue(i, j+1)
            dist += 1
        

        
        