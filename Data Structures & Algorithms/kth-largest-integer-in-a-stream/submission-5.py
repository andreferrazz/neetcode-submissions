from bisect import insort

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.largestNumbers = nums
        heapq.heapify(self.largestNumbers)
        while len(self.largestNumbers) > k:
            heapq.heappop(self.largestNumbers)

    def add(self, val: int) -> int:
        if len(self.largestNumbers) < self.k:
            heapq.heappush(self.largestNumbers, val)
        else:
            heapq.heappushpop(self.largestNumbers, val)
        return self.largestNumbers[0]
    