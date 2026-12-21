class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for x, y in points:
            heapq.heappush(heap, (-math.sqrt(x**2+y**2), x, y))
            if len(heap) > k:
                heapq.heappop(heap)
        
        print(heap)
        res = [[x[1], x[2]] for x in heap]
        return res