#can you assume the hand is divisible by the groupSize???
#Store counts of each number and decrease with every iteration of group size 
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand)%groupSize >0:
            return False
        hashM = {}
        for i in hand:
            hashM[i] = hashM.get(i, 0) +1
        hand.sort()
        for n in hand:
            if hashM[n]:
                for i in range(n, n+groupSize):
                    if not hashM.get(i, 0):
                        return False
                    hashM[i] -= 1
        return True




