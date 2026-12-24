class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict

        anaMap = defaultdict(list)
        result = []

        for string in strs:
            str_list = [0] * 26
            for char in string:
                key = ord(char) - ord('a')
                str_list[key] += 1
            anaMap[tuple(str_list)].append(string)

        for value in anaMap.values():
            result.append(value)
        
        return result

        