class Solution:
    def countBits(self, n: int) -> List[int]:
        # res = [0] * (n + 1)

        # for i in range(1, n + 1):
        #     res[i] = res[i >> 1] + (i & 1)

        # return res
        offset=1
        dp=[0]*(n+1)
        for i in range(1,n+1):
            if 2*offset==i:
                offset=i
            dp[i]=1+dp[i-offset] 
        return dp       
    
   