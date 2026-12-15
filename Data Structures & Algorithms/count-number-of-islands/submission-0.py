class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(x:int, y:int):
            if x >= len(grid) or y >= len(grid[0]) or x < 0 or y < 0 or grid[x][y] == "0":
                return
            grid[x][y] = "0"            
            dfs(x+1, y)
            dfs(x-1, y)
            dfs(x, y+1)
            dfs(x, y-1)
            
        i, j = 0, 0
        islands = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    dfs(i, j)
                    islands += 1
        
        return islands
        