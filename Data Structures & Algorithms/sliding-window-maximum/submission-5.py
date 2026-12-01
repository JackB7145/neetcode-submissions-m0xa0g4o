import heapq
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []  # max-heap via negated values: (-value, index)
        res = []

        for i, num in enumerate(nums):
            heapq.heappush(heap, (-num, i))

            # Window is [i - k + 1, i]; drop maxes that slid out on the left
            while heap[0][1] <= i - k:
                heapq.heappop(heap)

            # Start recording once the first full window is formed
            if i >= k - 1:
                res.append(-heap[0][0])

        return res