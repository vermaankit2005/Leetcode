class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        # return max profit from i
        @cache
        def dp(i: int, holding: bool) -> int:
            if i >= len(prices):
                return 0
            
            if not holding:
                buy = -prices[i] + dp(i+1, True)
                skip = dp(i+1, False)
                return max(buy, skip)
            else: # holding
                sell = prices[i] + dp(i+2, False)
                skip = dp(i+1, True)
                return max(sell, skip)
            
            return -1

        return dp(0, False)
        