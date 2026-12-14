class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        mx = max(nums)
        left = 0
        res = 0
        maxi = 0
        for right in range(len(nums)):
            maxi += mx == nums[right]
            while maxi >= k:
                maxi -= mx == nums[left]
                left += 1
            res += left
        return res
        
        