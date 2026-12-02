#keep track of current letters when none of them are present in the rest of the string then count the size of subtring and add to list O(n)
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        appear = {}
        res = []
        #i was going to store occurances
        for i in range(len(s)):
            appear[s[i]] = appear.get(s[i], 0) +1
        currS = 0
        unique = set()
        for i in range(len(s)):
            currS +=1
            unique.add(s[i])
            appear[s[i]]=appear.get(s[i],0) -1
            if appear.get(s[i], 0) == 0:
                unique.remove(s[i])   
            if not unique:
                res.append(currS)
                currS = 0
        return res
