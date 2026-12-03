class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        row,col=len(grid),len(grid[0])
        q=deque()
        visit=set()
        for i in range(row):
            for j in range(col):
                if(grid[i][j]==0):
                    q.append((i,j))
                    visit.add((i,j))
        dir=[(1,0),(0,1),(-1,0),(0,-1)]    
        def multibfs(r,c):
            if(min(r,c)<0 or r==row or c==col or (r,c) in visit or grid[r][c]==-1):
                return 
            visit.add((r,c))
            q.append([r,c])   

        dist=0
        while q:
            for i in range(len(q)):
                r,c=q.popleft()
                grid[r][c]=dist
                for dr,dc in dir:
                    nr=r+dr
                    nc=c+dc
                    multibfs(nr,nc)   
            dist+=1                  
        