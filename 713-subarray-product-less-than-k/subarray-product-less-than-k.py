class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k <= 1:
            return 0
        p = 1
        cnt = 0
        left =0
        n = len(nums)
        for right in range(n):
            p *= nums[right]
            while left < n and p >= k:
                p //= nums[left]
                left += 1
            cnt += (right -left+1)
        return cnt