class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # if not edges:
        #     return True
        # if len(edges) != n - 1:
        #     return False
        # neighbors = defaultdict(set)
        # for x, y in edges:
        #     neighbors[x].add(y)
        #     neighbors[y].add(x)
        
        # seen = set()
        # def dfs(n, parent):
        #     if n in seen:
        #         return False
        #     seen.add(n)
        #     for nei in neighbors[n]:
        #         if nei == parent:
        #             continue
        #         if not dfs(nei, n):
        #             return False
        #     return True
            
            

        # return dfs(edges[0][0], None) and len(seen) == n












        # 12.30.25
        # basically if you think like a graph, no cycle allowed
        if len(edges) == 0:
            return True
        if len(edges) !=  n - 1:
            return False
        adj = dict()
        for x, y in edges:
            if x not in adj:
                adj[x] = []
            if y not in adj:
                adj[y] = []
            adj[x].append(y)
            adj[y].append(x)
        
        visit = set()
        def dfs(node, parent):
            if node in visit:
                return False
            visit.add(node)
            for child in adj[node]:
                if child == parent:
                    continue
                if not dfs(child, node):
                    return False
            
            return True
        
        res = dfs(edges[0][0], None) and len(visit) == n
        # for i in range(n):
        #     if i not in adj:
        #         continue
        #     if not dfs(i, None):
        #         return False
        return res

