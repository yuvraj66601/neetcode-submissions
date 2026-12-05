class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n=len(nums)
        
        tempo,tesko=0,0
        for i in range(n+1):
            tempo=tempo^i
        for num in nums:
            tesko^=num

        res=tempo^tesko
        return res