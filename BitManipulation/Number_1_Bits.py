#we check if the last number is one if so we add to count and at each iteration we shift to next bit
class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        while n > 0:
            if (n & 1) == 1:
                count += 1
            n >>=1
        return count


        
