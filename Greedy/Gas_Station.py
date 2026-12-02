#brute -> we to circle back at every gas station O(n^2)
#opt-> if at any point we cant reach next gas station just return -1
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        #it would be impossible to reach back around
        if sum(gas) < sum(cost):
            return -1
        complete = 0
        res = 0
        idx = 0
        for idx in range(len(gas)):
            complete += gas[idx] - cost[idx]
            if complete < 0:
                complete = 0
                res = idx+1
           
        return res


        
