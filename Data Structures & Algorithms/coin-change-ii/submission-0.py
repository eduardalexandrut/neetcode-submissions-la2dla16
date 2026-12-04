class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}

        def dfs(i, change):
            if change < 0 or i >= len(coins):
                return 0

            if change == 0:
                return 1

            if (i, change) in memo:
                return memo[(i, change)]

            memo[(i, change)] = (
                dfs(i, change - coins[i]) +
                dfs(i + 1, change)
                )
            return memo[(i, change)]

        return dfs(0, amount)