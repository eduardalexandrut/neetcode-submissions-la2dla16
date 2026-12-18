class Solution:
    def findMin(self, nums: List[int]) -> int:

        l = 0
        r = len(nums) - 1
        curr = 0
        while l < r:
            curr = (r + l) // 2

            if nums[curr] < nums[r]:
                r = curr
            else:
                l = curr + 1
        
        return nums[l]