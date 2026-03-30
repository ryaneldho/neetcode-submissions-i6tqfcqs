class Solution:
    def minimumSemesters(self, n: int, relations: List[List[int]]) -> int:
        # you can take any # courses in a sem. so long as all prereqs for those courses were completed in the prev. semester
        # return min. num sem. you need to take all courses
        # bc we care abt. min # we could do BFS
        # and because we are dealing w/ prereqs we can use top. sort, so with BFS its Kahn's algorithm
        # in the kahns, we can process everything in the q at once, and that can count as a semester. then we also need to track number of 
        # things popped, if its == n then return # sem, else return 0

        adj = {}
        for i in range(1, n+1):
            adj[i] = []
        
        indegree = [0] * n
        for p, c in relations:
            adj[p].append(c)
            indegree[c-1] += 1
        
        q = deque()
        for i in range(1, n+1):
            if indegree[i-1] == 0:
                q.append(i)
        
        sem = 0
        cnt = 0
        while q:
            for _ in range(len(q)):
                node = q.popleft()
                cnt += 1
                for nei in adj[node]:
                    indegree[nei-1] -= 1
                    if indegree[nei-1] == 0:
                        q.append(nei)
                    
            sem += 1

        return sem if cnt == n else -1