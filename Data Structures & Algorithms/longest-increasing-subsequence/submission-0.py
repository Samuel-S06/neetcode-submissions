class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # Recursive Approach:
        # O(n^2) time, O(n^2) space = memo + call stack
        n = len(nums)
        memo = {} # key = (current index, prev index)

        def dfs(i, prev_idx):
            if i == n:
                return 0
            if (i, prev_idx) in memo:
                return memo[(i, prev_idx)]
            
            # exclude current index
            best = dfs(i + 1, prev_idx)
            
            # if sequence is increasing
            # best = max(including current index, excluding current index)
            if prev_idx == -1 or nums[prev_idx] < nums[i]:
                best = max(best, 1 + dfs(i + 1, i))

            memo[(i, prev_idx)] = best

            return best

        return dfs(0, -1)