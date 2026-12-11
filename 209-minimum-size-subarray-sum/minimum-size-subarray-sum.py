class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        dq = []
        ans = float('inf')
        left = 0
        n = len(nums)
        pre = [0]*(n+1)
        for i in range(n):
            pre[i+1] = pre[i]+nums[i]
        for i in range(n+1):
            while left < len(dq) and pre[i]-pre[dq[left]]>=target:
                ans = min(ans,i-dq[left])
                left += 1
            while left<len(dq) and pre[i] <= pre[dq[-1]]:
                dq.pop()
            dq.append(i)
        return 0 if ans == float('inf') else ans  
        