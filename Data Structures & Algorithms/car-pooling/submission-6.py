class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        '''
        the only way this is not possible is if the capacity is exceeded

        so we could do this in 2 ways. Its just merge intervals 2. so use 2 arrays with the number.

        otherwise, we can insert by 
        '''

        fromArr = []
        toArr = []
        for p, f, t in trips:
            fromArr.append((f, p))
            toArr.append((t, p))

        fromArr.sort()
        toArr.sort()

        total = 0
        idx = 0
        time = 0

        for f, p in fromArr:
            total += p
            time = f
            while idx < len(toArr) and toArr[idx][0] <= time:
                total -= toArr[idx][1]
                idx += 1
            
            if total > capacity:
                return False

        return True



