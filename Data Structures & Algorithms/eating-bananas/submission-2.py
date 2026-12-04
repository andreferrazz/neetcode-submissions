class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        if len(piles) > h:
            return 0

        def evaluateEatingSpeed(speed):
            count = 0
            for pile in piles:
                count += math.ceil(pile / speed)
                if count > h:
                    return False
            return True

        def findMinEatingSpeed(l, r, acc):
            if l > r:
                return acc
            
            mid = (l + r) // 2


            if evaluateEatingSpeed(mid):
                return findMinEatingSpeed(l, mid - 1, mid)
            else:
                return findMinEatingSpeed(mid + 1, r, acc)

        return findMinEatingSpeed(1, max(piles), 0)