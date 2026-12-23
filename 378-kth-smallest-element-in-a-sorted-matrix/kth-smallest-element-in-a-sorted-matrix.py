class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        m,n = len(matrix),len(matrix[0])
        def countLessOrEqual(x):
            cnt = 0
            c = n-1
            for r in range(m):
                while c >= 0 and matrix[r][c] > x:
                    c -= 1
                cnt += (c+1)
            return cnt
        l,r = matrix[0][0],matrix[-1][-1]
        while l<=r:
            mid = (l+r)//2
            if countLessOrEqual(mid) >= k:
                ans = mid
                r = mid-1
            else:
                l = mid+1
        return ans
        