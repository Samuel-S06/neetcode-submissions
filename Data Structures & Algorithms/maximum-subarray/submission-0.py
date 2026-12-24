class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        bestSum = float("-inf")
        currSum = float("-inf")
        
        for num in nums:
            if currSum + num < num:
                currSum = num
            else:
                currSum += num
            bestSum = max(bestSum, currSum)
        
        return bestSum