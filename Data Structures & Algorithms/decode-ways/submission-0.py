class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        memo = {}

        def jump(i):
            # base cases
            if i == n:
                return 1
            if s[i] == "0":
                return 0
            if i in memo:
                return memo[i]
            
            # recursive call -- one digit
            ways = jump(i + 1)
            if i < n and 10 <= int(s[i:i + 2]) <= 26:
                ways += jump(i + 2)
            
            memo[i] = ways

            return ways

        return jump(0)
        