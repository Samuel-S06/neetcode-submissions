class Solution:
    def countSubstrings(self, s: str) -> int:
        l, r = 0, 0 
        count = 0

        def expand(l, r):
            nonlocal count

            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1
            
            # pointers BEFORE the while condition broke

        for i in range(len(s)):
            expand(i, i) # odd case
            expand(i, i + 1) #even case

        return count

        