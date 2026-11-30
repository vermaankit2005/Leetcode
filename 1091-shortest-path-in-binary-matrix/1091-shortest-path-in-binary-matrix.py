    
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
            
        if grid[0][0] == 1 or grid[len(grid) - 1][len(grid[0]) - 1] == 1:
            return -1

        length = 1
        que = deque()
        visited = set()

        que.append((0, 0))
        visited.add((0, 0))
        navigate = [(0, 1), (0 , -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (-1, 1), (1, -1)]
            
        while que:
            for _ in range(len(que)):
                row, col = que.popleft()
                
                if row == len(grid) - 1 and col == len(grid[0]) - 1:
                    return length

                for dr, dc in navigate:
                    n_row = row + dr
                    n_col = col + dc

                    if n_row < 0 or n_col < 0 or n_row >= len(grid) or n_col >= len(grid[0]) or (n_row, n_col) in visited or grid[n_row][n_col] == 1:
                            continue
                        
                    que.append((n_row, n_col))
                    visited.add((n_row, n_col))

            length += 1

        return -1     
                