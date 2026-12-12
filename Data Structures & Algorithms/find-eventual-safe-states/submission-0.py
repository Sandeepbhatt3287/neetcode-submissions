from collections import deque
from typing import List

class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        v = len(graph)
        
        # 1. Build a reversed graph and track original outdegrees (as reversed indegrees)
        rev_graph = [[] for _ in range(v)]
        indegree = [0] * v

        for u in range(v):
            for neig in graph[u]:
                rev_graph[neig].append(u)
                indegree[u] += 1  # u has an outgoing edge to neig

        # 2. Start with terminal nodes (nodes that originally had 0 outgoing edges)
        q = deque([i for i in range(v) if indegree[i] == 0])
        safe = []

        # 3. Work backward to find all nodes that only lead to safe nodes
        while q:
            node = q.popleft()
            safe.append(node)

            for prev_node in rev_graph[node]:
                indegree[prev_node] -= 1
                if indegree[prev_node] == 0:
                    q.append(prev_node)

        # 4. Sort the safe nodes in ascending order as required
        return sorted(safe)
