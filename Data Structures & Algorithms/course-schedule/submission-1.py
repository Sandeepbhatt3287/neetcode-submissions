class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        indegree = [0] * numCourses

        adj = [[] for i in range(numCourses)]

        for src , dst in prerequisites:
            indegree[dst] +=1
            adj[src].append(dst)
        
        q = deque( i for i in range(numCourses) if indegree[i] ==0)
        
        finish =0
        while q:
            node = q.popleft()

            #  question related logic here
            finish +=1

            for neig in adj[node]:
                indegree[neig] -=1

                if indegree[neig] == 0:
                    q.append(neig)
            
        return finish == numCourses
