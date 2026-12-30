class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        best = 0
        charSet = set()

        for r in range(len(s)):   
            # Expand: r + 1

            # Shrink
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1

            # Record
            charSet.add(s[r])
            best = max(best, len(charSet))

        return best


