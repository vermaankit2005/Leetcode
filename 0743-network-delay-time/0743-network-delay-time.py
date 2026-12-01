import heapq
class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:

        adj = {}
        shortest = {}
        heap = []
        max_time = float('-inf')

        for i in range(1, n + 1):
            adj[i] = []

        for src, dst, wgt in times:
            adj[src].append((dst, wgt))

        heapq.heappush(heap, (0, k))

        while heap:
            cnw, cn = heapq.heappop(heap)
            if cn in shortest:
                continue
            max_time = max(max_time, cnw)
            shortest[cn] = cnw

            for dst, wgt in adj[cn]:
                if dst in shortest:
                    continue
                heapq.heappush(heap, (cnw + wgt, dst))

        if len(shortest) != n:
            return -1

        return max_time
        

        