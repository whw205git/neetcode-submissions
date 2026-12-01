class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Base cases
        hold = -prices[0]
        sold = 0
        rest = 0

        for price in prices[1:]:
            prev_hold = hold
            prev_sold = sold
            prev_rest = rest

            # continue to hold, or buy after resting
            hold = max(prev_hold, prev_rest - price)
            # sell what we held
            sold = prev_hold + price
            # keep resting, or cooldown
            rest = max(prev_rest, prev_sold)

        # holding on last day is never optimal
        return max(sold, rest)
