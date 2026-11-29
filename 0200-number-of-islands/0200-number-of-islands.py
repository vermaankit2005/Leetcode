class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        count = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                
                if (row, col) in visited:
                    continue
                
                if grid[row][col] == "1":
                    count += 1
                    self.dfs(row, col, visited, grid)
                
        return count
    
    traverse = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def dfs(self, row, col, visited, grid):
        if (row, col) in visited or row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]) or grid[row][col] == "0":
            return

        visited.add((row, col))

        for dr, dc in self.traverse:
            self.dfs(row+dr , col+dc, visited, grid)
 