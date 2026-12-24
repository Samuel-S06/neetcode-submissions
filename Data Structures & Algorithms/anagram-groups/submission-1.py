class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict

        anaMap = defaultdict(list)
        result = []

        for string in strs:
            key = "".join(sorted(string))
            anaMap[key].append(string)

        for str_list in anaMap.values():
            result.append(str_list)

        return result