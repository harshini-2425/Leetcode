from collections import deque
class Solution:
    def maximumRobots(self, chargeTimes: list[int], runningCosts: list[int], budget: int) -> int:
        n = len(chargeTimes)
        cur = i = 0
        d = deque()
        for j in range(n):
            cur += runningCosts[j]
            while d and chargeTimes[d[-1]] <= chargeTimes[j]:
                d.pop()
            d.append(j)
            if chargeTimes[d[0]] + (j-i+1)*cur > budget:
                if d[0] == i:
                    d.popleft()
                cur -= runningCosts[i]
                i+= 1
        return n-i