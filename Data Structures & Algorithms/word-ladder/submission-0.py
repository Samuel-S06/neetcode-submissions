from collections import defaultdict
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        

        patternMap = defaultdict(list)
        hasEndWord = False

        # Ex: "*at" --> ["sat", "bat"]
        for word in wordList:
            if word == endWord:
                hasEndWord = True
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i+1:]
                patternMap[pattern].append(word)
        
        if not hasEndWord:
            return 0
        
        # (word, steps)
        q = deque()
        q.append((beginWord, 1))
        visited = set()
        visited.add(beginWord)
        
        # bfs
        def bfs(q):
            while q:
                word, steps = q.popleft()
                if word == endWord:
                    return steps
                
                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i+1:]
                    for nei in patternMap[pattern]:
                        if nei not in visited:
                            q.append((nei, steps + 1))
                            visited.add(nei)
            return 0

        return bfs(q)
            


        