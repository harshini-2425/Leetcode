class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        seen = set()
        l = 0
        cur_sum =0
        res = 0
        for r in range(len(nums)):
            cur_sum += nums[r]
            while nums[r] in seen or r-l+1 > k:
                cur_sum -= nums[l]
                seen.remove(nums[l])
                l += 1
            if r-l+1 == k:
                res = max(res,cur_sum)
            seen.add(nums[r])
        return res