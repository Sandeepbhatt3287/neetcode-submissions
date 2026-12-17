class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        visit = set()
        n = len(edges)
        adj = [[] for _ in range(n+1)]
        indegree = [0] * (n +1)
        res = []
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
            indegree[v] += 1
            indegree[u] += 1
        

        q = deque([ i for i in range(1,n+1) if indegree[i] == 1])

        while q:

            node = q.popleft()

            indegree[node] -=1

            for neig in adj[node]:

                indegree[neig] -=1

                if indegree[neig] == 1:
                    q.append(neig)
            
        for u,v in reversed(edges):
            if indegree[u] ==2 and indegree[v]:
                return [u,v]
        
        return []

