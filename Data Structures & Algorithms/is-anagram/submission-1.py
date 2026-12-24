class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        anaList = [0] * 26

        for char in s:
            key = ord(char) - ord('a')
            anaList[key] += 1
        
        for char in t:
            key = ord(char) - ord('a')
            anaList[key] -= 1
        
        for num in anaList:
            if num != 0:
                return False
        
        return True