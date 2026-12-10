class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        memo = [[-1] * 2 for _ in range(len(nums))]
        if n == 1:
            return nums[0]


        def fun(i,flag):
            if flag and i==n-1:
                return 0
            if i>=n:
                return 0
            if memo[i][flag]!=-1:
                return memo[i][flag]    
            memo[i][flag]=max((nums[i]+fun(i+2,flag)),fun(i+1,flag))    
            return memo[i][flag]

        tot=max(fun(0,1),fun(1,0))  
        return tot     
        
