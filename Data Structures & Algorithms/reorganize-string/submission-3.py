class Solution:
    def reorganizeString(self, s: str) -> str:
        mp = {}
        for c in s:
            mp[c] = mp.get(c, 0) + 1

        res = []

        heap = [(-mp[c], c) for c in mp]
        heapq.heapify(heap)

        last = None

        while len(res) != len(s):
            if not heap and last:
                return ""

            cnt, char = heapq.heappop(heap)
            res.append(char)

            if last:
                heapq.heappush(heap, (last[0], last[1]))

            last = (cnt+1, char) if cnt+1 < 0 else None


        return ''.join(res)

