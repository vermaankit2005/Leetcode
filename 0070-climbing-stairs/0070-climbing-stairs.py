class Solution:
    def climbStairs(self, n: int) -> int:

        # how many distant ways to reach at i
        @cache
        def dp(i: int) -> int:
            
            if i <= 0:
                return 0

            if i == 1 or i == 2:
                return i
            
            return dp(i-1) + dp(i-2)
        
        return dp(n)



        