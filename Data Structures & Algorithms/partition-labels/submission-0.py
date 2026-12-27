class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_idx = {}
        for i in range(len(s)):
            num = s[i]
            last_idx[num] = i
        
        result = []
        l = 0
        last = 0

        for i in range(len(s)):
            num = s[i]
            last = max(last, last_idx[num])
            if i == last:
                result.append(last - l + 1)
                l = i + 1
            
        return result
            
            
            

        