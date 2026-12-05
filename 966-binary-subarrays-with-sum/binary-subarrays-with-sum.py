class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        return self.atMost(nums,goal)-self.atMost(nums,goal-1)
    def atMost(self,nums,goal):
        head = tail = 0
        sum_ = 0
        res = 0
        for head in range(len(nums)):
            sum_ += nums[head]
            while sum_ > goal and tail <= head:
                sum_ -= nums[tail]
                tail += 1
            res += head-tail+1
        return res