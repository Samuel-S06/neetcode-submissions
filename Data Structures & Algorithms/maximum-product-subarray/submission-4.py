class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        # Seed with nums[0] instead of +/-inf so 0 and negative values stay well-defined
        # Ex: (inf) * (-3) is +inf --> destroys min(inf * -3, -inf * -3, -3) --> -inf instead of -3 in nums[0]
        curr_min, curr_max = nums[0], nums[0]
        best_max = nums[0]

        for i in range(1, len(nums)):
            # Compute all candidates from the previous step before updating min/max
            # so a negative num can flip curr_min into the new max without stale reads
            candidates = (curr_min * nums[i], curr_max * nums[i], nums[i])
            curr_min = min(candidates)
            curr_max = max(candidates)
            best_max = max(best_max, curr_max)

        return best_max
