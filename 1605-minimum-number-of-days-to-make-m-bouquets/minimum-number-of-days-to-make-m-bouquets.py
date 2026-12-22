class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        if m*k > len(bloomDay):
            return -1
        def isPossible(bloomDay,m,k,mid):
            tot = 0
            flw = 0
            for b in bloomDay:
                if b <= mid:
                    flw += 1
                    if flw == k:
                        tot += 1
                        flw = 0
                else:
                    flw = 0
                if tot >= m:
                    return True
            return False
                
        l,h = 1,max(bloomDay)
        while l<h:
            mid = (l+h)//2
            if isPossible(bloomDay,m,k,mid):
                h = mid
            else:
                l = mid+1
        return l      