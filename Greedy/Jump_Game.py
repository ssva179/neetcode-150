



#at each position you move forward nums[i] position
#Brute force-> at each position we try all options if it was 2 we can move forward 1 or 2 and we do this at all paths
#Optimization-> O(n) -> traverse in reverse order if we can reach end then we move goal back
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums)-1
        for i in range(len(nums)-1, -1, -1):
            if i + nums[i] >= goal:
                goal = i
        if goal == 0:
            return True
        else:
            return False
