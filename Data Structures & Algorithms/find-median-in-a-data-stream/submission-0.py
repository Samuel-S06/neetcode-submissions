class MedianFinder:

    def __init__(self):
        self.lower = [] # max heap of lower half
        self.higher = [] # min heap of upper half        

    def addNum(self, num: int) -> None:
        high = self.higher
        low = self.lower
        if high and num > high[0]:
            heapq.heappush(high, num)
        else:
            heapq.heappush(low, -num)
        
        if len(high) > len(low) + 1:
            number = heapq.heappop(high) # number --> positive
            heapq.heappush(low, -number) # number --> negative
        if len(low) > len(high) + 1:
            number = heapq.heappop(low) # number --> negative
            heapq.heappush(high, -number) # number --> positive


    def findMedian(self) -> float:
        high = self.higher
        low = self.lower
        if len(high) > len(low):
            return high[0]
        elif len(high) < len(low):
            return -low[0]
        else:
            return (high[0] + -low[0]) / 2.0

        