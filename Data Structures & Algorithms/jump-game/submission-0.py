class Solution:
    def canJump(self, nums: List[int]) -> bool:
        goal = len(nums) - 1

        for i in range(len(nums) - 2, -1, -1):
            start = nums[i]
            if i + start < goal:
                continue
            else:
                goal = i
        
        if goal != 0:
            return False
        
        return True
