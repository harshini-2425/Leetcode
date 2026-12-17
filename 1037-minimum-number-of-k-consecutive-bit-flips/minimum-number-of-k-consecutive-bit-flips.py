from collections import deque
class Solution:
    def minKBitFlips(self, nums: list[int], k: int) -> int:
        n = len(nums)
        flag = 0
        res = 0
        dq = deque()
        for i in range(n):
            if i >= k:
                flag ^= dq.popleft()
            if flag == 1:
                nums[i] ^= 1
            if nums[i] == 0:
                if i+k>n:
                    return -1
                flag ^= 1
                res += 1
                dq.append(1)
            else:
                dq.append(0)
        return res