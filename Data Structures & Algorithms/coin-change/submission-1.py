class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [0] + [float('inf')] * amount

        for i in range(amount):
            total = i+1
            for coin in coins:
                if total-coin > 0:
                    dp[total] = min(dp[total-coin]+1, dp[total])
                elif total-coin == 0:
                    dp[total] = 1

        return -1 if dp[amount] == float('inf') else dp[amount]
        