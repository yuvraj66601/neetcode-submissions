class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:
        row,col=len(grid),len(grid[0])
        direction=[(1,0),(0,1),(-1,0),(0,-1)]
        #pacific=atlantic=false
        pac=[[False]* col for _ in range(row)]
        atl=[[False]* col for _ in range(row)]

        def bfs(source,ocean):
            q=deque(source)
            while q:
                r,c=q.popleft()
                ocean[r][c]=True
                for dr,dc in direction:
                    nr,nc=r+dr,c+dc
                    if(0<=nr<row and 0<=nc<col and not ocean[nr][nc] and grid[nr][nc]>=grid[r][c]):
                        q.append((nr,nc))


        pacific=[]
        atlantic=[]
        for c in range(col):
            pacific.append((0,c))
            atlantic.append((row-1,c))


        for r in range(row):
            pacific.append((r,0))
            atlantic.append((r,col-1))   

        bfs(pacific,pac)
        bfs(atlantic,atl)


        res=[]


        for r in range(row):
            for c in range(col):
                if pac[r][c] and atl[r][c]:
                    res.append([r,c])
        return res            

        