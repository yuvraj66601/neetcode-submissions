class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        dp=[-1]*(n+1)


        def fun(i):
            if i>=n:
                return 0
            if i==n-1:
                return nums[i]
            if dp[i]!=-1:
                return dp[i]    
            dp[i]=max((nums[i]+fun(i+2)),(fun(i+1))) 

            return dp[i]

        total=max(fun(0),fun(1))
        return total           
        