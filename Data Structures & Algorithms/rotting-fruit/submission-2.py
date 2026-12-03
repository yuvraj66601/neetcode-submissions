class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row,col=len(grid),len(grid[0])
        dir=[(1,0),(0,1),(0,-1),(-1,0)]
        #visit=[[False for _ in range(col)]for _ in range(row)]
        #visit=set()
        q=deque()
        for i in range(row):
            for j in range(col):
                if(grid[i][j]==2):
                    q.append((i,j))
                    #visit.add((i,j))


        def trav(r,c):
            if(r in range (row) and c in range(col) and grid[r][c]==1): 
            #visit.add((r,c))
                q.append([r,c])
                grid[r][c]=2  


        steps=0
        while q:
            for i in range(len(q)):
                r,c= q.popleft()
                for dr,dc in dir:
                    trav(r+dr,c+dc)       
            steps+=1
        
        allseen=False
        for i in range(row):
            for j in range(col):
                if (grid[i][j]==1):
                    return -1
                
        return max(0,steps-1)


        