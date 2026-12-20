class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges) + 1
        parent = [ i for i in range(n)]
        rank = [1] * n


        def find(x):
            if parent[x] == x:
                return x
            
            parent[x] = find(parent[x])

            return parent[x]
        
        def union(x,y):


            p1 , p2 = find(x) , find(y)

            if p1 == p2:
                return False
            

            if rank[p1] > rank[p2]:
                parent[p2] = p1
                rank[p1]  += rank[p2]
            
            else:
                parent[p1] = parent[p2]
                rank[p2] += rank[p1]
            
            return True
        
        for u,v in edges:
            if not union(u,v):
                return [u,v]

