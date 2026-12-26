class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        
        n = len(tasks)

        tasks = [(tasks[idx][0], tasks[idx][1], idx) for idx in range(len(tasks))]
        tasks.sort(reverse=True)

        res = []
        turn = 0

        heap = []
        while len(res) < n:
            while tasks and tasks[-1][0] < turn:
                _, pT, idx = tasks.pop()
                heapq.heappush(heap, (pT, idx))
            
            if not heap and tasks:
                turn = tasks[-1][0] + 1
                continue 

            pT, idx = heapq.heappop(heap)
            turn += pT
            res.append(idx)

        return res

