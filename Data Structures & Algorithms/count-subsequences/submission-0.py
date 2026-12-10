class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        
        memo = {}

        def dfs(i, j):

            if j == len(t):
                return 1

            if i == len(s):
                return 0

            if (i, j) in memo:
                return memo[(i, j)]

            path1 = 0
            path2 = 0

            path1 = dfs(i + 1, j) # skip current character in s

            if s[i] == t[j]:
                path2 = dfs(i+1, j + 1) # keep current char in s

            memo[(i, j)] = path1 + path2
            return memo[(i, j)]
        
        return dfs(0,0)