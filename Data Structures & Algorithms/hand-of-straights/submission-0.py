from collections import Counter

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        
        freqMap = Counter(hand)

        for num in sorted(freqMap):
            count = freqMap[num]

            for i in range(groupSize):
                new = num + i
                # not enough consecutive numbers for groupSize sequence
                if freqMap[new] < count:
                    return False
                freqMap[new] -= count
        
        return True

   
        

        