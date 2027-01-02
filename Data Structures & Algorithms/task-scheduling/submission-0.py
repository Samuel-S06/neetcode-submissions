from collections import Counter
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks) # dict --> 'A': 3
        maxHeap = []
        time = 0  
        cooldown = deque() # (remaining count, time until cooldown ends)

        # make maxHeap of (freq, letter)
        for freq in count.values():
            maxHeap.append(-freq)

        heapq.heapify(maxHeap)

        while maxHeap or cooldown:
            time += 1

            if maxHeap:
                freq = heapq.heappop(maxHeap) + 1 # freq = freq left for letter
                if freq < 0:
                    cooldown.append((freq, time + n))
            else:
                time = cooldown[0][1] # jump stright to next letter instead of incrementing time 1 by 1
            
            if cooldown and cooldown[0][1] == time:
                heapq.heappush(maxHeap, cooldown[0][0])
                cooldown.popleft()

        return time