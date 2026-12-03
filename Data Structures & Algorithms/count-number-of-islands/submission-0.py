class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count=0
        directions=[[1,0],[-1,0],[0,1],[0,-1]]
        len1 = len(grid)       
        len2 = len(grid[0]) 
        #vis_array=[[False for _ in range(len2)] for _ in range(len1)]

        def dig(r,c):
            if(r<0 or c<0 or r>=len1 or c>=len2 or grid[r][c]=="0"):
                return 
            grid[r][c]='0'
            for dr,dc in directions:
                dig(r+dr,c+dc)    
        for row in range(len1):
            for item in range(len2):
                if grid[row][item]=='1':
                    dig(row,item)
                    count+=1

        return count            


        