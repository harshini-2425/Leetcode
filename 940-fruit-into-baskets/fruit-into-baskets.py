class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        last = second_last = -1
        cur = res = last_count = 0
        for i in fruits:
            if i == last or i == second_last:
                cur += 1
            else:
                cur = last_count+1
            if i == last:
                last_count += 1
            else:
                last_count = 1
                second_last,last = last,i
            res = max(res,cur)
        return res

        
