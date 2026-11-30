class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        globalMax = float("-inf")
        currMax = 0

        for n in nums:
            if currMax < 0:
                currMax = 0
            currMax += n
            globalMax = max(currMax, globalMax)

        return globalMax