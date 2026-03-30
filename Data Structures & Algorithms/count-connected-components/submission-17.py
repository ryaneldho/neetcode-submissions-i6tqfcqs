class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # adj = {}
        # for i in range(n):
        #     adj[i] = set()
        # for x, y in edges:
        #     adj[x].add(y)
        #     adj[y].add(x)
        # seen = set()
        # print(adj)
        # def dfs(node):
        #     if node in seen:
        #         return False
        #     print(node)
        #     seen.add(node)
        #     for nei in adj[node]:
        #         if nei in seen:
        #             continue
        #         else:
        #             dfs(nei)
        #     return True
        # res = 0
        # for node in adj:
        #     if dfs(node):
        #         res += 1
        # return res


        # Union find
        # par = [i for i in range(n)] # index represents node, parent[i] represents value of the node
        # # union find works by having a forest of trees (start with n trees for each node), and as you go through
        # # each edge, you connect the trees and decrement num components.
        # # ex is if [0, 1] is an edge, when you process it , 0 is parent of 1. 
        # rank = [1] * n # just an optimization to make sure you have a tree like 0 -> (1, 2) rather than like 
        # # 0 -> 1 -> 2 when you add nodes to a forest. minimizes the height of the graph.
        # def find(n1):
        #     res = n1
        #     while res != par[res]:
        #         # path compression below. basically makes future finds faster so rather than being like 2->3->1, its (2,3) -> 1
        #         par[res] = par[par[res]] # optimization for LL
        #         res = par[res]
        #     return res

        #     # below is recursive impl.
        #     # if par[n1] != n1:
        #     #     return find(par[n1])
        #     # else:
        #     #     return n1
        # def union(n1, n2):
        #     # print(par)
        #     # print(rank)
        #     p1, p2 = find(n1), find(n2)
        #     # print(p1)
        #     # print(p2)
        #     if p1 == p2:
        #         return 0 # they are connected alr, not a new component
        #     if rank[p2] > rank[p1]: # p2 will be parent of p1
        #         par[p1] = p2
        #         rank[p2] += rank[p1]
        #     else:
        #         par[p2] = p1
        #         rank[p1] += rank[p2]
        #     return 1 # they are not alr connected, new component
        # res = n
        # for n1, n2 in edges:
        #     res -= union(n1, n2)
        # # print(par)
        # # print(rank)
        # return res


        # 12.30.25
        # adj = dict()
        # for x, y in edges:
        #     if x not in adj:
        #         adj[x] = []
        #     if y not in adj:
        #         adj[y] = []
        #     adj[x].append(y)
        #     adj[y].append(x)
        
        # visit = set()
        # cycle = set()
        # def dfs(node):
        #     if node in visit:
        #         return
        #     visit.add(node)
        #     if node in adj:
        #         for nei in adj[node]:
        #             dfs(nei)
        #     return
            
        # res = 0
        # for i in range(n):
        #     if i in visit:
        #         continue
        #     dfs(i)
        #     res += 1
        # return res 




        # 2.3.26 Union find try
        par = [i for i in range(n)]
        rank = [1] * n
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]] # optimization to flatten tree, makes future finds much quicker
                x = par[x]
            return x
        
        def union(a, b):
            parA, parB = find(a), find(b)
            if parA == parB:
                return 0
            ra, rb = rank[parA], rank[parB]
            if rb > ra: # make ra greater for simplicity
                ra, rb = rb, ra
                parA, parB = parB, parA
            par[parB] = parA # make ra the parent of rb
            rank[parA] += rank[parB] # we never care abt rb after this, but we do care abt ra rank 
            return 1
            
        res = n
        for a, b in edges:
            res -= union(a, b)
        return res
