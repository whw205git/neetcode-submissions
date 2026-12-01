from functools import cache

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        a = [1] + nums + [1]

        @cache
        def best(i: int, j: int) -> int:
            return max((a[i]*a[k]*a[j] + best(i, k) + best(k, j)
                    for k in range(i+1, j)), default=0)
        
        return best(0, len(a)-1)
        