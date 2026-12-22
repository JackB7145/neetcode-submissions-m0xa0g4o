class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        mp = Counter(tasks)
        heap = [(-mp[c], c) for c in mp]

        heapq.heapify(heap)
        queue = deque()

        time = 0

        while heap:
            while queue and queue[0][0] <= time:
                _, cnt, char = queue.popleft()
                heapq.heappush(heap, (cnt, char))

            cnt, char = heapq.heappop(heap)

            if cnt + 1 != 0:
                queue.append((time + n + 1, cnt + 1, char))  # <-- the fix

            time += 1

            if not heap and queue:
                t, cnt, char = queue.popleft()
                heapq.heappush(heap, (cnt, char))
                time = t

        return time