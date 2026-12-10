class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        memo = {}

        def dfs(i, j):
            if len(s1) + len(s2) != len(s3):
                return False

            if i == len(s1) and j == len(s2):
                return True

            if (i,j) in memo:
                return memo[(i,j)]

            path1 = False
            path2 = False
            
            if i < len(s1) and s1[i] == s3[ i + j]:
                path1 = dfs(i + 1, j)
            if j < len(s2) and s2[j] == s3[i + j]:
                path2 = dfs(i, j + 1)

            memo[(i,j)] = path1 or path2
            return memo[(i,j)]

        return dfs(0, 0)

            

            