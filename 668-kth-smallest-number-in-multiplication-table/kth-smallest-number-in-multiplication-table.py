class Solution:
    def findKthNumber(self, m: int, n: int, k: int) -> int:
        def count(x):
            return sum(min(x//i,n) for i in range(1,m+1))
        l = 0
        r = m*n
        ans = 0
        while l <= r:
            mid = (l+r)//2
            if count(mid) < k:
                l = mid+1
            else:
                r,ans = mid-1,mid
        return ans