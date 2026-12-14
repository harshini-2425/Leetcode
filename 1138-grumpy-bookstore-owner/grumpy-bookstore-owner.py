class Solution:
    def maxSatisfied(self, customers: list[int], grumpy: list[int], minutes: int) -> int:
        gt = 0
        pre = [0]*len(grumpy)
        for i in range(len(customers)):
            if grumpy[i] == 0:
                gt += customers[i]
            else:
                pre[i] = customers[i]
        s = sum(pre[:minutes])
        res = s
        for i in range(minutes,len(pre)):
            s += pre[i]
            s -= pre[i-minutes]
            res = max(res,s)
        return res+gt 