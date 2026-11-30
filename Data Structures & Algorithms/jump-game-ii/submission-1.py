class Solution:
    def jump(self, nums: List[int]) -> int:
        l = r = 0
        farthest = 0
        sol = 0

        while r < len(nums) - 1:
            farthest = max(i + nums[i] for i in range(l, r + 1))
            l = r
            r = farthest
            sol += 1
        return sol