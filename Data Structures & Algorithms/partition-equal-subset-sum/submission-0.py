class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False

        target = total // 2
        dp = [True] + [False] * target

        for num in nums:
            for s in range(target, num-1, -1):
                dp[s] = dp[s] or dp[s-num]
            if dp[target]:
                break
        
        return dp[target]