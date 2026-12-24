class Solution:
    def jump(self, nums: List[int]) -> int:
        l, r, longest_right = 0, 0, 0
        jumps = 0

        while r < len(nums) - 1:
            for i in range(l, r + 1):
                longest_right = max(longest_right, i + nums[i])
            l = r + 1
            r = longest_right
            jumps += 1
        
        return jumps


        