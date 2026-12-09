class Solution:
    def climbStairs(self, n: int) -> int:
        dp=[-1]*(n+1)

        def fun(i):
            if i<=1:
                return 1
            if dp[i]!=-1:
                return dp[i]

            dp[i]=fun(i-1)+fun(i-2)  
            return dp[i]  
        return fun(n)    

        