class Solution:
    def reverseBits(self, n: int) -> int:
        res=0
        for i in range(0,32):
            curr_bit=(n>>i)&1
            if curr_bit:
                res|=(1<<(31-i))
        return res