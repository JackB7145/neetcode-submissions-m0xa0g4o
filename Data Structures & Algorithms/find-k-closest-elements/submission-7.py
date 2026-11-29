class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l, r = 0, len(arr)-1
        while l <= r:
            m = (l+r)//2
            if arr[m] < x:
                l = m + 1
            else:
                r = m - 1

        idx = l 
        left = []
        right = []
        while len(left) + len(right) < k:
            leftOffset = len(left)
            rightOffset = len(right)

            leftIdx = idx - 1 - leftOffset   # left side starts at idx-1
            rightIdx = idx + rightOffset     # right side starts at idx

            leftVal = arr[leftIdx] if 0 <= leftIdx < len(arr) else float('inf')
            rightVal = arr[rightIdx] if 0 <= rightIdx < len(arr) else float('inf')

            if abs(x-leftVal) <= abs(x-rightVal):
                left.append(leftVal)
            else:
                right.append(rightVal)

        return left[::-1] + right