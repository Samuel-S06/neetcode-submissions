class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        s1_arr = [0] * 26
        s2_arr = [0] * 26
        # Making windows of size len(s1)
        for i in range(len(s1)):
            key1 = ord(s1[i]) - ord('a')
            key2 = ord(s2[i]) - ord('a')
            s1_arr[key1] += 1
            s2_arr[key2] += 1
        
        matches = 0
        # get matches
        for i in range(26):
            if s1_arr[i] == s2_arr[i]:
                matches += 1
        
        if matches == 26:
            return True
        
        # 2 pointer
        l = 0

        for r in range(len(s1), len(s2)):
            l_char = ord(s2[l]) - ord('a')
            # matches before change
            if s1_arr[l_char] == s2_arr[l_char]:
                matches -= 1
            
            s2_arr[l_char] -= 1
            # matches after change
            if s1_arr[l_char] == s2_arr[l_char]:
                matches += 1

            r_char = ord(s2[r]) - ord('a')
            # matches before change
            if s1_arr[r_char] == s2_arr[r_char]:
                matches -= 1
            
            s2_arr[r_char] += 1
            # matches after change
            if s1_arr[r_char] == s2_arr[r_char]:
                matches += 1
            
            l += 1
        
            if matches == 26:
                return True
        
        return False

        
