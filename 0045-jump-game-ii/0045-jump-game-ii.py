class Solution:
    def jump(self, nums: list[int]) -> int:

        # min number of jumps from i
        @cache
        def dfs(i: int, total: int) -> int:
            
            if total >= len(nums) -1:
                return 0
            
            min_jump = float('inf')
            for j in range(nums[i], 0, -1):
                total = j + i
                min_jump = min(min_jump, 1 + dfs(i+j , total))
            
            return min_jump
            
        return dfs(0, 0)
        