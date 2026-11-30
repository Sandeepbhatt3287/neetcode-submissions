# class Solution:
#     def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:
        
#         def toposort(edges,k):
#             adj = {}

#             for u, v in edges:
#                 adj[u].append(v)
            
#             visit = set()
#             st = []

#             for i in range(k):
#                 if i  not in visit:
#                     dfs(i , visit, adj , st, cycle)
#                     if cycle == True:
#                         return []
            
#             return st[::-1]
        

#         def dfs(i, visit, adj, st, cycle):

#             visit[i] = 1

#             for neig in adj[i]:
#                 if visit[neig] == 0:
#                     dfs(neig,adj,visit,st,cycle)
#                 elif visit[neig] ==1:
#                     cycle = True
#                     return

#             visit[i] = 2
#             st.append(i)
        
#         row_order = toposort(rowConditions,k)
#         if not row_order: return []

#         col_order = toposort(colConditions,k)
#         if not col_order: return []

#         for i in range(k):
#             for j in range(k):
#                 if row_order[i] == col_order[j]:
#                     matrix[i][j] = row_order[i]

#         return matrix

class Solution:
    def buildMatrix(self, k: int, rowConditions: list[list[int]], colConditions: list[list[int]]) -> list[list[int]]:

        def toposort(edges: list[list[int]]) -> list[int]:
            # nodes are numbered 1 through k, so leave slot 0 unused
            adj = [[] for _ in range(k + 1)]
            for u, v in edges:
                adj[u].append(v)

            # 0 unvisited, 1 on the current path, 2 fully done
            visit = [0] * (k + 1)
            order = []

            # returns false when it runs into a cycle
            def dfs(node: int) -> bool:
                visit[node] = 1

                for nei in adj[node]:
                    if visit[nei] == 1:
                        return False
                    if visit[nei] == 0:
                        if not dfs(nei):
                            return False

                visit[node] = 2

                # everything that must follow this node is already recorded
                order.append(node)
                return True

            for i in range(1, k + 1):
                if visit[i] == 0:
                    if not dfs(i):
                        return []

            # postorder puts dependents first, so flip it
            order.reverse()
            return order

        row_order = toposort(rowConditions)
        if not row_order:
            return []

        col_order = toposort(colConditions)
        if not col_order:
            return []

        # where each value sits along each axis
        col_of = [0] * (k + 1)
        for j in range(k):
            col_of[col_order[j]] = j

        matrix = [[0] * k for _ in range(k)]

        for i in range(k):
            value = row_order[i]
            matrix[i][col_of[value]] = value

        return matrix
