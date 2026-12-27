class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        # Type: Space-Optimized variables
        prev2 = cost[0]  # dp[0]
        prev1 = cost[1]  # dp[1]

        for i in range(2, len(cost)):
            curr = cost[i] + min(prev1, prev2)
            prev2 = prev1
            prev1 = curr

        # Imagine the top of the staircase sits at index n with cost 0;
        # we can step onto it from n - 1 (prev1) or n - 2 (prev2)
        return min(prev1, prev2)