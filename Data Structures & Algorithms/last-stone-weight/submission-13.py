class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-n for n in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            x, y = -heapq.heappop(heap), -heapq.heappop(heap)

            if abs(x-y) != 0:
                heapq.heappush(heap, -abs(x-y))

        return 0 if not heap else -heap[0]