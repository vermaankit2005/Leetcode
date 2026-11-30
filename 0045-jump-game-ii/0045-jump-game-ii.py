class Solution:
    def jump(self, nums: list[int]) -> int:

        # min number of jumps from i
        @cache
        def dfs(i: int) -> int:
            
            if i >= len(nums) -1:
                return 0
            
            min_jump = float('inf')
            for j in range(nums[i], 0, -1):

                min_jump = min(min_jump, 1 + dfs(i+j))
            
            return min_jump
            
        return dfs(0)
        



        