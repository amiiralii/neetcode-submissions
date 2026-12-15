from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        rottens, fresh, time = deque(), 0, 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    rottens.append((i,j))
                if grid[i][j] == 1:
                    fresh += 1
        
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        while rottens and fresh > 0:
            l = len(rottens)
            for _ in range(l):
                x, y = rottens.popleft() 
                neighbors = [(x + d1, y + d2) for d1, d2 in directions]  
                for (n_x, n_y) in neighbors:
                    if n_x >= 0 and n_y >= 0 and n_x < rows and n_y < cols and grid[n_x][n_y] == 1:
                        grid[n_x][n_y] = 2
                        rottens.append( (n_x, n_y) )             
                        fresh -= 1                    
            time += 1
        if fresh == 0:
            return time
        else: 
            return -1


