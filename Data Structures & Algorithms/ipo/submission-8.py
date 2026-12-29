import heapq
from typing import List

class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        # Sort projects by the capital required to start them
        projects = sorted(zip(capital, profits))

        max_heap = []  # profits of affordable projects (negated, since heapq is a min-heap)
        i = 0          # next project we haven't unlocked yet

        for _ in range(k):
            # Unlock every project we can afford with our current capital
            while i < len(projects) and projects[i][0] <= w:
                heapq.heappush(max_heap, -projects[i][1])
                i += 1

            # Nothing affordable, so capital can never grow again
            if not max_heap:
                break

            # Take the most profitable affordable project
            w += -heapq.heappop(max_heap)

        return w