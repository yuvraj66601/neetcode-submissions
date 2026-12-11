# class Solution:
#     def longestPalindrome(self, s: str) -> str:
#         resIdx = 0
#         resLen = 0

#         def expand(l, r):
#             nonlocal resIdx, resLen

#             while l >= 0 and r < len(s) and s[l] == s[r]:
#                 if (r - l + 1) > resLen:
#                     resIdx = l
#                     resLen = r - l + 1

#                 l -= 1
#                 r += 1
        
#         for i in range(len(s)):
#             expand(i, i)      # odd length palindrome
#             expand(i, i + 1)  # even length palindrome

#         return s[resIdx: resIdx + resLen]


class Solution:
    def longestPalindrome(self, s: str) -> str:
        resIdx,resLen=0,0
        n=len(s)


        memo=[[False]* n for _ in range(n)]
        
        for i in range(n-1,-1,-1):
            for j in range(i,n):
                if s[i]==s[j] and (j-i<=2 or memo[i+1][j-1]):
                    memo[i][j]=True
                    if resLen<(j-i+1):
                        resIdx=i
                        resLen=j-i+1

        return s[resIdx:resIdx+resLen]                



