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












        # # 12.30.25
        # # basically if you think like a graph, no cycle allowed
        # if len(edges) == 0:
        #     return True
        # if len(edges) !=  n - 1:
        #     return False
        # adj = dict()
        # for x, y in edges:
        #     if x not in adj:
        #         adj[x] = []
        #     if y not in adj:
        #         adj[y] = []
        #     adj[x].append(y) # adding both ways allows you to go up / down the tree
        #     adj[y].append(x)
        
        # visit = set()
        # def dfs(node, parent):
        #     if node in visit:
        #         return False
        #     visit.add(node)
        #     for child in adj[node]:
        #         if child == parent:
        #             continue
        #         if not dfs(child, node):
        #             return False
            
        #     return True
        
        # # no matter where you start, you can go up/down the tree
        # res = dfs(edges[0][0], None) and len(visit) == n
        # return res





        # 3.1.26
        # Tree has n nodes and n-1 edges, that can be the first check
        # No cycles either allowed. Every node also needs to be connected
        # could do BFS top. sort, and if you hit every node, then you have a tree, if you don't then you have cycle.
        # make adj. list, then make a list of indegrees. if any indegree is 0, that node is unreachable. base case would be 1 node, just return True
        # then case to add to queue for BFS is an indegree of 1. Increment res for every processed node.
        # if n -1 != len(edges):
        #     return False
        # if n == 1:
        #     return True
        # adj = defaultdict(list)
        # for x, y in edges:
        #     adj[x].append(y)
        #     adj[y].append(x)
        
        # indegree = [0] * n
        # q = deque()
        # seen = set()
        # for i in range(n):
        #     incoming = len(adj[i])
        #     if incoming == 0: # isolated node
        #         return False
            
        #     indegree[i] = incoming
        #     if incoming == 1:
        #         q.append(i)
        #         seen.add(i)
        
        # processed = 0
        # while q:
        #     node = q.popleft()
        #     processed += 1

        #     for nei in adj[node]:
        #         indegree[nei] -= 1
        #         if indegree[nei] == 1 and nei not in seen:
        #             q.append(nei)
        #             seen.add(nei)
        
        # return processed == n


        # 3.1.26 Union find

        if len(edges) != n - 1:
            return False
        if n == 1:
            return True
        
        par = [i for i in range(n)]
        rank = [1] * n

        def find(node):
            while node != par[node]:
                par[node] = par[par[node]]
                node = par[node]
            return node
        
        def union(a, b):
            parA, parB = find(a), find(b)
            if parA == parB:
                return 0
            
            rankA, rankB = rank[parA], rank[parB]

            if rankA < rankB: # B will be the parent of A
                par[parA] = parB
                rank[parB] += rank[parA]
            else:
                par[parB] = parA
                rank[parA] += rank[parB]
            return 1
        
        connected = 0
        for x, y in edges:
            connected += union(x, y)
        return connected == n - 1





































