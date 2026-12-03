class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions=[[1,0],[0,1],[-1,0],[0,-1]]
        row=len(grid)
        col=len(grid[0])
        max_area=0

        def dig(r,c):
            if(r<0 or c<0 or r>=row or c>=col or grid[r][c]==0):
                return 0
            grid[r][c]=0
            area=1
            for dr,dc in directions:
                area+=dig(r+dr,c+dc)   
            return area      
                
        for i in range(row):
            for j in range(col):
                if grid[i][j]==1:
                    area=dig(i,j)
                    max_area=max(max_area,area)

        return max_area            

        