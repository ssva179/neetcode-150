#by keeping track of the max we can optimize to O(n).
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currM = nums[0]
        currSum = 0
        for i in nums:
            if currSum < 0:
                currSum = 0
            currSum += i
            currM = max(currM, currSum)
        return currM
