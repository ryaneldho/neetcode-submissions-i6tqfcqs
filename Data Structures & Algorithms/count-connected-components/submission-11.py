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
        par = [i for i in range(n)] # index represents node, parent[i] represents value of the node
        # union find works by having a forest of trees (start with n trees for each node), and as you go through
        # each edge, you connect the trees and decrement num components.
        # ex is if [0, 1] is an edge, when you process it , 0 is parent of 1. 
        rank = [1] * n # just an optimization to make sure you have a tree like 0 -> (1, 2) rather than like 
        # 0 -> 1 -> 2 when you add nodes to a forest. minimizes the height of the graph.
        def find(n1):
            # res = n1
            # while res != par[res]:
            #     par[res] = par[par[res]] # optimization for LL
            #     res = par[res]
            # return res
            if par[n1] != n1:
                return find(par[n1])
            else:
                return n1
        def union(n1, n2):
            # print(par)
            # print(rank)
            p1, p2 = find(n1), find(n2)
            # print(p1)
            # print(p2)
            if p1 == p2:
                return 0
            if rank[p2] > rank[p1]: # p2 will be parent of p1
                par[p1] = p2
                rank[p2] += rank[p1]
            else:
                par[p2] = p1
                rank[p1] += rank[p2]
            return 1
        res = n
        for n1, n2 in edges:
            res -= union(n1, n2)
        # print(par)
        # print(rank)
        return res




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
