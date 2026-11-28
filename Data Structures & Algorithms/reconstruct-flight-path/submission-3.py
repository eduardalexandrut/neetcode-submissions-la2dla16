class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = collections.defaultdict(list)

        for src, dst in tickets:
            adj[src].append(dst)

        for src in adj:
            adj[src].sort(reverse=True)
        
        sol = []
        def dfs(node):
            while adj[node]:
                nei = adj[node].pop()
                dfs(nei)                
            sol.append(node)

        dfs("JFK")
        return sol[::-1]
