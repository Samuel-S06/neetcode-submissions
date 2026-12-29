class Solution:
    def longestPalindrome(self, s: str) -> str:
        l, r = 0, 0 
        best_start, best_len = 0, 0

        def expand(l, r):
            nonlocal best_start, best_len

            while l >= 0 and r < len(s) and s[l] == s[r]:
                if best_len < r - l + 1:
                    best_len = r - l + 1
                    best_start = l
                l -= 1
                r += 1

        for i in range(len(s)):
            expand(i, i) # odd case
            expand(i, i + 1) #even case

        return s[best_start: best_start + best_len]

        