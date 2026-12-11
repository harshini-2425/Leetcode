class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        cur = sum(nums[:k])
        res = cur/k
        for i in range(k,len(nums)):
            cur += nums[i]
            cur -= nums[i-k]
            res = max(res,cur/k)
        return res