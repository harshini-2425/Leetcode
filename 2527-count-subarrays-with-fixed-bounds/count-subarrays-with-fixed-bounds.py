class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        mini = -1
        maxi = -1
        st = -1
        cnt = 0
        valid = 0
        for i in range(len(nums)):
            if nums[i] > maxK or nums[i] < minK:
                st = i
            if minK == nums[i]:
                mini = i
            if maxK == nums[i]:
                maxi = i
            valid = max(0,min(mini,maxi)-st)
            cnt += valid
        return cnt
        