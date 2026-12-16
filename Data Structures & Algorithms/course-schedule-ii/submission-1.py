class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for u,v in prerequisites:
            adj[u].append(v)
            indegree[v] +=1
        visit = set()
        
        res = []
        finish = 0
        q = deque([ i for i in range(numCourses) if indegree[i] == 0 ])


        while q:
            node = q.popleft()
            res.append(node)
            finish +=1


            for neig in adj[node]:
                indegree[neig] -=1
                if indegree[neig] == 0:
                    q.append(neig)
        

        return [] if finish != numCourses else res[::-1]




