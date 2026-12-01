from functools import cache

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        a = [1] + nums + [1]
        n = len(a)
        dp = [[0]*n for _ in range(n)]

        for length in range(2, n):
            for i in range(n-length):
                j = i+length
                for k in range(i+1, j):
                    dp[i][j] = max(dp[i][j], a[i]*a[k]*a[j] + dp[i][k] + dp[k][j])

        return dp[0][n-1]

        # @cache
        # def best(i: int, j: int) -> int:
        #    return max((a[i]*a[k]*a[j] + best(i, k) + best(k, j)
        #            for k in range(i+1, j)), default=0)
        # return best(0, len(a)-1)
        