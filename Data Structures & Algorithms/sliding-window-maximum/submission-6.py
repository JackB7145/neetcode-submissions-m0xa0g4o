from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()  # indices; their values are in decreasing order
        res = []

        for i, num in enumerate(nums):
            # Drop the front index if it has slid out of the window
            if dq and dq[0] <= i - k:
                dq.popleft()

            # Drop smaller values from the back: they can never be a max again
            while dq and nums[dq[-1]] < num:
                dq.pop()

            dq.append(i)

            if i >= k - 1:
                res.append(nums[dq[0]])

        return res
        