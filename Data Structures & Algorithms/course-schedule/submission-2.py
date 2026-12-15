class Solution:
    def canFinish(self, n: int, prerequisites: List[List[int]]) -> bool:
        
        # n = len(prerequisites)
        adj = [[] for _ in range(n)]

        indegree = [0]*n

        for u,v in prerequisites:
            adj[u].append(v)
            indegree[v] +=1

        q = deque([i for i in range(n) if indegree[i] == 0])


        finish = 0
        while q:
            node = q.popleft()
            finish +=1


            for neig in adj[node]:
                indegree[neig] -=1
                if indegree[neig] == 0:
                    q.append(neig)

        
        return finish == n