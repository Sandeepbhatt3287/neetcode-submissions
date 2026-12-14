"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        otn = {}

        def dfs(node):
            if node in otn:
                return otn[node]

            copy = Node(node.val)

            otn[node] = copy

            for neig in node.neighbors:
                copy.neighbors.append(dfs(neig))
            return copy
        
        if node:
            return dfs(node)
        else:
           return None
        