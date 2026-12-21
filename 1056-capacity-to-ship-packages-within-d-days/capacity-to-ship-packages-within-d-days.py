class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        low,high = max(weights),sum(weights)
        while low<high:
            mid,need,cur = (low+high)//2,1,0
            for w in weights:
                if cur+w > mid:
                    need += 1
                    cur = 0
                cur += w
            if need > days:
                low = mid+1
            else:
                high = mid
        return low
        