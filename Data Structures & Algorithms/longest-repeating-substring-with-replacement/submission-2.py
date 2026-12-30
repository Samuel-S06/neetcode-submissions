from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        freqMap = defaultdict(int)
        maxFreq = 0
        max_len = 0

        l = 0

        for r in range(len(s)):
            # Expand
            freqMap[s[r]] += 1
            maxFreq = max(maxFreq, freqMap[s[r]])

            # Shrink
            while (r - l + 1) - maxFreq > k:
                freqMap[s[l]] -= 1
                maxFreq = max(maxFreq, freqMap[s[l]])
                l += 1
                
            # Record
            max_len = max(max_len, r - l + 1)

        return max_len
        