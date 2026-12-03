class Solution:
    def isValid(self,s:str) ->bool:
        balance=0
        for char in s:
            if char =="(":
                balance+=1
            elif char ==")":
                balance-=1
            if balance<0:
                return False
        return balance==0            

    def funny(self,i:int,j:int,stri,ans):
        if(i==0 and j==0):
            if (self.isValid(stri)):
                ans.append(stri)
            return
        if i>0:
            self.funny(i-1,j,stri+"(",ans)    
        if j>0:
            self.funny(i,j-1,stri+")",ans)        


                
    def generateParenthesis(self, n: int) -> List[str]:
        ans=[]
        str=""
        self.funny(n,n,str,ans)
        return ans



        