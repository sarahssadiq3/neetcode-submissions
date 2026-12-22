class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        memo={}
        def path(r,c):
            if r < 0 or c < 0:
                return float('inf')
            if r==0 and c==0:
                return grid[r][c]
            if (r,c) in memo:
                return memo[(r,c)]
        
            memo[(r,c)] = grid[r][c] + min(path(r-1,c), path(r,c-1))
            return memo[(r,c)]
        return path(len(grid)-1 , len(grid[0])-1)
        