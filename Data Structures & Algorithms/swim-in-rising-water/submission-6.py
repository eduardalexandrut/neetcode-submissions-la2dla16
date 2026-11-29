class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        h = [(grid[0][0], 0, 0)]
        visited = set()

        while h:
            cost, rr, cc = heapq.heappop(h)

            if (rr, cc) in visited:
                continue

            visited.add((rr, cc))

            if rr == ROWS - 1 and cc == COLS - 1:
                return cost

            for dr, dc in directions:
                nr = rr + dr
                nc = cc + dc

                if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in visited:
                    heapq.heappush(h, (max(cost, grid[nr][nc]), nr, nc))