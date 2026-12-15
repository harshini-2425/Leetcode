class Solution:
    def minSwaps(self, nums: list[int]) -> int:
        n = len(nums)
        totalOnes = sum(nums)
        if totalOnes <= 1 or totalOnes == n:
            return 0
        curOnes = 0
        maxWindow = 0
        for i in range(2*n):
            curOnes += nums[i%n]
            if i >= totalOnes:
                curOnes -= nums[(i-totalOnes)%n]
            if i >= totalOnes-1:
                maxWindow = max(maxWindow,curOnes)
        return totalOnes - maxWindow
        