class Solution:
    def isHappy(self, n: int) -> bool:

        def sumSquare(n):
            res = 0
            while n > 0:
                curr = n % 10
                n = n // 10
                res += curr*curr
            return res

        seen = set()
        while n not in seen:
            seen.add(n)
            n = sumSquare(n)
            if n == 1:
                return True
        return False



        
