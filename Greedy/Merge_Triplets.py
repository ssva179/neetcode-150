
Share Solution


#brute iterate through every triplet and see if they contain the values needed to achieve target triplet
#optimization discard triplets greater than target since we have to calculate the max but max should not be greater than target
#clarify -> Should i check for pairs that reach target or can they accumulate
class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        prev = [0,0,0]
        for t in triplets:
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue
            else:
                ai = max(prev[0], t[0])
                bi = max(prev[1], t[1])
                ci = max(prev[2], t[2])
                prev = [ai, bi, ci]
        if prev == target:
            return True
        return False
