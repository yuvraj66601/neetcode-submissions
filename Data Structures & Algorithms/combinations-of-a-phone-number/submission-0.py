class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        letters={
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz",
            }
        res=[]
        n=len(digits)


        def bactrack(i,cur):
            if len(cur)==n:
                res.append(cur)
                return
            for ch in letters[digits[i]]:
                bactrack(i+1,cur+ch)

        if digits:
            bactrack(0,"")

        return res            


        