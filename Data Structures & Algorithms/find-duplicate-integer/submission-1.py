class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # for num in nums :
        #     idx = abs(num) - 1
        #     if nums[idx] < 0 :
        #         return abs(num)
        #     nums[idx] *= -1
        # return -1
        #----------------------------------
        #------Binary Search--------------
        n=len(nums)
        low=0
        high=n-1

        while low<high:
            mid=low+(high-low)//2
            value=sum(1 for num in nums if num<=mid)
            if value <=mid:
                low=mid+1
            else:
                high=mid
        return low            


