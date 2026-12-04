class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        directions = [[1,0], [-1,0], [0, 1], [0, -1]]
        ROWS = len(matrix)
        COLS = len(matrix[0])
        memo = {}

        def dfs(r,c):

            if (r, c) in memo:
                return memo[(r,c)]

            best = 0
            for dr, dc in directions:
                nr = dr + r
                nc = dc + c

                if 0 <= nr < ROWS and 0 <= nc < COLS and matrix[nr][nc] >matrix[r][c]:
                    best = max(best, dfs(nr, nc))

            memo[(r,c)] = 1 + best
            return memo[(r,c)]
        sol = 0
        for r in range(ROWS):
            for c in range(COLS):
                sol = max(sol, dfs(r,c))

        return sol