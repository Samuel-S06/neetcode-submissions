class Solution:
    def checkValidString(self, s: str) -> bool:
        min_open = 0
        max_open = 0

        for char in s:
            if char == "(":
                min_open += 1
                max_open += 1
            elif char == ")":
                min_open -= 1
                max_open -= 1
            else: # "*" case
                min_open -= 1 # if ")"
                max_open += 1 # if "("
        
            # Invariant: min_open <= max_open

            # if max_open < 0, then min_open < 0 
            # Too much ")"
            if max_open < 0:
                return False
            
            # if max_open >= 0, min_open remains valid
            # Clamp lower bound: an extra ")" means "*" should've been " " (empty)
            if min_open < 0:
                min_open = 0
        
        return min_open == 0
        

        