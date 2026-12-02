#initial thought is to use a stack to check for validity 
#we have two cases left and right how do we handle keeping in mind the **
#add all left p and * to stack, if we reach ) pop
#if left p stack is still populated pop * if were able to
#if at the end only * stack is populated return true if left stack is still populated return false
class Solution:
    def checkValidString(self, s: str) -> bool:
        stackP=[]
        stackS=[]
        for c in range(len(s)):
            if s[c] == "(":
                stackP.append(c)
            elif s[c] =="*":
                stackS.append(c)
            #this deals with right parenthesis check
            elif s[c] == ")":
                if stackP:
                    stackP.pop()
                elif stackS:
                    stackS.pop() 
                else:
                    return False
        while stackP:
            if stackS and stackS[-1] > stackP[-1]:
                stackS.pop()
                stackP.pop()
            else:
                return False
        return True

        
