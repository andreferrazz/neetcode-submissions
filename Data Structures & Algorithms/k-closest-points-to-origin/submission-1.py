class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        if k <= 0 or len(points) <= k:
            return points

        maxHeap = []

        for i in range(len(points)):
            distance = self.calculateDistanceFromOrigin(points[i])
            if k > 0:
                heapq.heappush_max(maxHeap, (distance, points[i]))
                k -= 1
            else:
                heapq.heappushpop_max(maxHeap, (distance, points[i]))

        result = []

        for i in range(len(maxHeap)):
            result.append(maxHeap[i][1])

        return result

    def calculateDistanceFromOrigin(self, point):
        return math.sqrt(point[0] ** 2 + point[1] ** 2)