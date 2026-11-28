class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = collections.defaultdict(list)
        for src, dst, time in times:
            adj[src].append((dst, time))

        h = [(0, k)]
        sol = 0
        visited = set()

        while h:
            time, node = heapq.heappop(h)

            if node in visited:
                continue

            visited.add(node)

            sol = time

            for dst, cost in adj[node]:
                if dst not in visited:
                    heapq.heappush(h, (time + cost, dst))
        
        return sol if len(visited) == n else -1
        
