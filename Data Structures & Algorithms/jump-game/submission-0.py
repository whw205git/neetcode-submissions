class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Version 1
        # max_reach = 0
        # for i, jump in enumerate(nums):
        #     if i > max_reach:
        #         return False            
        #     max_reach = max(max_reach, i + jump)
        #     if max_reach >= len(nums)-1:
        #         return True
        # return True

        # Version 2
        goal = len(nums)-1

        for i in range(len(nums)-2, -1, -1):
            if i + nums[i] >= goal:
                goal = i

        return goal == 0

