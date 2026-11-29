class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:

        visited = set()
        max_area = 0

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                
                if grid[r][c] != 0 and (r,c) not in visited:
                    max_area = max(max_area, self.dfs(r, c, visited, grid))

        return max_area

    traverse = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    def dfs(self, r, c, visited, grid):
        if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]) or (r, c) in visited or grid[r][c] == 0:
            return 0

        visited.add((r,c))
        area = 1
        
        for dr, dc in self.traverse:
            area += self.dfs(r+dr, c+dc, visited, grid)
        
        return area
        
        