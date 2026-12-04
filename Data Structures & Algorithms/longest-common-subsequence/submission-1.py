class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}

        def dfs(i,j):
            if i >= len(text1) or j >= len(text2):
                return 0

            if (i, j) in memo:
                return memo[(i,j)]

            a = 0
            b = 0
            if text1[i] == text2[j]:
                a = 1 + dfs(i + 1, j + 1)
            else:
                b = max(dfs(i + 1, j), dfs(i, j + 1))

            memo[(i, j)] = max(a, b)
            return memo[(i, j)]

            #return sol

        return dfs(0, 0)
