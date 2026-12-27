class Solution:
    def climbStairs(self, n: int) -> int:
        prev1 = 1 # curr - 1
        prev2 = 1 # curr - 2

        for _ in range(2, n + 1):
            curr = prev1 + prev2 # curr = (curr - 1) + (curr - 2)
            prev2 = prev1
            prev1 = curr
        
        return prev1