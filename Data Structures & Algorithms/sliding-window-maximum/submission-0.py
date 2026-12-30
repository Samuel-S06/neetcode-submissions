class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # monotonic deque: indices are in ascending order
        # while the values at those indices are in descending order
        dq = deque()
        result = []

        for r in range(len(nums)):
            # Shrink left: index out of current window
            while dq and dq[0] < r - k + 1:
                dq.popleft()

            # Shink right: candidates < nums
            while dq and nums[dq[-1]] <= nums[r]:
                dq.pop()

            # Expand
            dq.append(r)

            # Record
            if r >= k - 1:
                result.append(nums[dq[0]])

        return result               
        
        