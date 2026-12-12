class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]   # padding: every balloon always has two neighbours
        memo = {}

        def dfs(l, r):
            # best coins from bursting ALL balloons strictly in [l, r],
            # knowing that nums[l-1] and nums[r+1] are still standing
            if l > r:
                return 0                       # empty interval: nothing to burst
            if (l, r) in memo:
                return memo[(l, r)]

            best = 0
            for k in range(l, r + 1):          # k = the LAST balloon burst in [l, r]
                coins = nums[l - 1] * nums[k] * nums[r + 1]   # k's neighbours at that moment
                coins += dfs(l, k - 1)         # everything left of k, burst before k
                coins += dfs(k + 1, r)         # everything right of k, burst before k
                best = max(best, coins)

            memo[(l, r)] = best
            return best

        return dfs(1, len(nums) - 2)           # the real balloons, without the padding