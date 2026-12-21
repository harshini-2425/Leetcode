class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        def feasible(speed:int) -> bool:
            return sum((p-1)//speed+1 for p in piles) <= h
        low = 1
        high = max(piles)
        while low < high:
            mid = (low+high)//2
            if feasible(mid):
                high = mid
            else:
                low = mid+1
        return low