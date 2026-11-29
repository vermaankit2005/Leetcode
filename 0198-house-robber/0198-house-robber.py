class Solution:
    def rob(self, nums: list[int]) -> int:
        max_loot = float('-inf')
        @cache
        def dp(i: int) -> int:
            if i >= len(nums):
                return 0
            
            # Skip
            skip_loot = dp(i+1)

            # Take
            take_loot = nums[i] + dp(i+2)

            max_loot = max(skip_loot, take_loot)
            
            return max_loot

        return dp(0)