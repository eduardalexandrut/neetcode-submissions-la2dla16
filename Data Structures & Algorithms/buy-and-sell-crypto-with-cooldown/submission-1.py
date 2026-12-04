class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        memo = {}

        def dfs(i, have):
            if i >= len(prices):
                return 0

            if (i, have) in memo:
                return memo[(i, have)]

            sell = 0
            keep = 0
            buy = 0
            dbuy = 0

            if have:
                sell = prices[i] + dfs(i + 2, False)
                keep = dfs(i + 1, have)
            else:
                buy = -prices[i] + dfs(i + 1, True)
                dbuy = dfs(i + 1, have)

            memo[(i, have)] = max(sell, keep, buy, dbuy)
            return memo[(i, have)]

        return dfs(0, False)