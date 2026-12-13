class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        n = len(nums)
        total = sum(nums)
        target = total-x
        if target < 0:
            return -1
        if target == 0:
            return n
        l = 0
        cur = 0
        le = -1
        for r in range(n):
            cur += nums[r]
            while cur > target:
                cur -= nums[l]
                l += 1
            if cur == target:
                le = max(le,r-l+1)
        if le == -1:
            return -1
        return n-le