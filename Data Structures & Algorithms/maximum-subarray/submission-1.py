class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        bestSum, currSum = float("-inf"), float("-inf")

        for num in nums:
            currSum = max(currSum + num, num)
            bestSum = max(bestSum, currSum)

        return bestSum
        