class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n+1)]

        for u,v,t in times:
            adj[u].append((v,t))
        

        visit = set()

        minheap = [(0,k)]
        t =0


        while minheap:
            w, node = heapq.heappop(minheap)

            if node in visit:
                continue
            visit.add(node)
            t = w


            for node2 ,nxt_w in adj[node]:
                if node2 not in visit:
                    heapq.heappush(minheap,(nxt_w + w , node2))
        
        return t if len(visit) == n else -1