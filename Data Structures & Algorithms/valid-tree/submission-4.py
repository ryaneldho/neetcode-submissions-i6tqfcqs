class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if not edges:
            return True
        if len(edges) != n - 1:
            return False
        neighbors = defaultdict(set)
        for x, y in edges:
            neighbors[x].add(y)
            neighbors[y].add(x)
        
        seen = set()
        def dfs(n, parent):
            if n in seen:
                return False
            seen.add(n)
            for nei in neighbors[n]:
                if nei == parent:
                    continue
                if not dfs(nei, n):
                    return False
            return True
            
            

        return dfs(edges[0][0], None) and len(seen) == n