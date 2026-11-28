class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}

        def dfs(r, c):
            if r == m - 1 and c == n - 1:
                return 1
            
            if (r, c) in memo:
                return memo[(r,c)]
            bottom = 0   
            if r + 1 < m:
                bottom = dfs(r + 1, c)

            right = 0
            if c + 1 < n:
                right = dfs(r, c + 1)
            memo[(r, c)] = bottom + right
            return memo[(r, c)]

        return dfs(0, 0)