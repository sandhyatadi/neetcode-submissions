class MedianFinder:

    def __init__(self):
        self.lower_half = []
        self.upper_half = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.lower_half, -num)
        largest_low = -heapq.heappop(self.lower_half)
        heapq.heappush(self.upper_half, largest_low)

        if len(self.upper_half) > len(self.lower_half):
            smallest_upper = heapq.heappop(self.upper_half)
            heapq.heappush(self.lower_half, -smallest_upper)

    def findMedian(self) -> float:
        if not self.lower_half:
            return -1
        if len(self.lower_half) > len(self.upper_half):
            return float(-self.lower_half[0])
        return (-self.lower_half[0] + self.upper_half[0])/2
        
        