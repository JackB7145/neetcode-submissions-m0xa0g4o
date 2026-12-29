class MedianFinder:

    def __init__(self):
        self.h1 = []
        self.h2 = []
        
    def addNum(self, num: int) -> None:
        heapq.heappush(self.h1, -num)
        while len(self.h1) > len(self.h2) + 1:
            heapq.heappush(self.h2, -heapq.heappop(self.h1))

        while self.h2 and -self.h1[0] > self.h2[0]:
            temp = -heapq.heappop(self.h1)
            heapq.heappush(self.h1, -heapq.heappop(self.h2))
            heapq.heappush(self.h2, temp)

    def findMedian(self) -> float:
        if len(self.h1) == len(self.h2):
            return (-self.h1[0]+self.h2[0])/2

        return -self.h1[0]
        
        