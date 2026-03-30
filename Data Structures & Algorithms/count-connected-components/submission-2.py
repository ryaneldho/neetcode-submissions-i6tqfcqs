class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not edges:
            return n
        adj = {}
        for i in range(n):
            adj[i] = set()
        for x, y in edges:
            adj[x].add(y)
            adj[y].add(x)
        seen = set()
        print(adj)
        def dfs(node):
            if node in seen:
                return False
            print(node)
            seen.add(node)
            if node in adj:
                for nei in adj[node]:
                    print("nei" + str(nei))
                    if nei in seen:
                        continue
                    else:
                        dfs(nei)
            return True
        res = 0
        for node in adj:
            if dfs(node):
                res += 1
        return res