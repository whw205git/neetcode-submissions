class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def rob_linear(houses: List[int]) -> int:
            prev1 = 0
            prev2 = 0

            for house in houses:
                current = max(prev2 + house, prev1)
                prev2 = prev1
                prev1 = current

            return prev1

        # either rob the first house, or the last house
        return max(rob_linear(nums[1:]), rob_linear(nums[:-1]))
