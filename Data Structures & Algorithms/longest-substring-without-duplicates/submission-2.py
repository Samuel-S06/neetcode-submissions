class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        best = 0
        charSet = set()

        for r in range(len(s)):            
            # Shrink (switched)
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1

            # Expand (switched)   
            charSet.add(s[r])

            
            # Record
            best = max(best, len(charSet))

        return best


