class Solution:
    def countSubstrings(self, s: str) -> int:
        n=len(s)
        res=0

        def check(l,r):
            nonlocal res
            while l>=0 and r<n and s[l]==s[r]:
                res+=1
                l-=1
                r+=1

        for i in range(n):
            check(i,i)
            check(i,i+1)

        return res            
        