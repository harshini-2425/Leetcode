class Solution:
    def countSubarrays(self, nums: list[int], k: int) -> int:
        cnt = 0
        sum_ = 0
        left = 0
        for right in range(len(nums)):
            sum_ += nums[right]
            while sum_*(right-left+1) >= k:
                sum_ -= nums[left]
                left += 1
            cnt += (right-left+1)
        return cnt


        