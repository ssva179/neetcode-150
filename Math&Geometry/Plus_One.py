class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = False

        for i in range(len(digits)-1, -1, -1):
            if digits[i] < 9:
                digits[i]+=1
                return digits
            
            #right == 0 and we add 1 to next
            digits[i] = 0
        #if we get here it means there were all 9
        return [1] + digits
            
        
