class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        curr_min, curr_max = nums[0], nums[0]
        best_max = nums[0]

        for i in range(1, len(nums)):
            candidates = (curr_min * nums[i], curr_max * nums[i], nums[i])
            curr_min = min(candidates)
            curr_max = max(candidates)
            best_max = max(best_max, curr_max)

        return best_max
