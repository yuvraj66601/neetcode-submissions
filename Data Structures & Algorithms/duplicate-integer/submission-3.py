# class Solution:
#     def hasDuplicate(self, nums: List[int]) -> bool:
#         window={}
#         for i in nums:
#             window[i]=1+window.get(i,0)
#             if window[i]>1:
#                 return True

#         return False
                

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        return len(set(nums))<len(nums)

        