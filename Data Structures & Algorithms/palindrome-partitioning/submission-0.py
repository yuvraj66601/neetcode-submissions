class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n=len(s)
        res=[]
        sone=[]


        def bactrack(i):
            if i==n:
                res.append(sone.copy())
                return

            for j in range(i,n):
                if self.isPali(s,i,j):
                    sone.append(s[i:j+1])
                    bactrack(j+1)
                    sone.pop()
        bactrack(0)
        return res


    def isPali(self,s,l:int,r:int):
        while l<r:
            if s[l]!=s[r]:
                return False
            l+=1
            r-=1
        return True        


                
        