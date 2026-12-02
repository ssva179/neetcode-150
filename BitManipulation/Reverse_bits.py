class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            currB = (n>>i) & 1
            res = res | (currB << (31-i))
        return res

        
