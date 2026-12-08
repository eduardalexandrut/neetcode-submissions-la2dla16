class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo = {}

        def dfs(i, j):
            if i == len(word1):
                return len(word2) - j      # insert the rest of word2
            if j == len(word2):
                return len(word1) - i      # delete the rest of word1
            if (i, j) in memo:
                return memo[(i, j)]

            if word1[i] == word2[j]:
                res = dfs(i + 1, j + 1)    # match for free
            else:
                res = 1 + min(
                    dfs(i, j + 1),         # insert word2[j]
                    dfs(i + 1, j),         # delete word1[i]
                    dfs(i + 1, j + 1),     # replace word1[i] with word2[j]
                )

            memo[(i, j)] = res
            return res

        return dfs(0, 0)