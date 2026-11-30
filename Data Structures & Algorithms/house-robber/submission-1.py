class Solution:
    def rob(self, nums: List[int]) -> int:
        prev1 = 0
        prev2 = 0

        for num in nums:
            current = max(prev2 + num, prev1)
            prev2 = prev1
            prev1 = current

        return current
        
        # if len(nums) == 1:
        #     return nums[0]

        # dp = [0] * len(nums)
        # dp[0] = nums[0]
        # dp[1] = max(nums[0], nums[1])

        # for i in range(2, len(nums)):
        #     # Either rob this house and two houses before, or rob the house before
        #     dp[i] = max(dp[i-2] + nums[i], dp[i-1])

        # return dp[len(nums)-1]

        