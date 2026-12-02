class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr_sum = max_sum = nums[0]

        for num in nums[1:]:
            # either extend the array or start fresh
            curr_sum = max(curr_sum + num, num)
            # update global max
            max_sum = max(curr_sum, max_sum)
        
        return max_sum