class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = dict()
        for task in tasks:
            count[task] = count.get(task, 0) + 1
        
        maxHeap = []
        for v in count.values():
            maxHeap.append(v)
        heapq.heapify_max(maxHeap)

        cycleCount = 0
        cooldownQueue = deque()

        while maxHeap or cooldownQueue:
            cycleCount += 1

            if not maxHeap:
                cycleCount = cooldownQueue[0][1]
            else:
                taskCount = heapq.heappop_max(maxHeap) - 1
                if taskCount > 0:
                    cooldownQueue.append((taskCount, cycleCount + n))
            
            if cooldownQueue and cooldownQueue[0][1] == cycleCount:
                heapq.heappush_max(maxHeap, cooldownQueue.popleft()[0])

        return cycleCount
        