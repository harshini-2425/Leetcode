from collections import Counter

class Solution:
    def threeSumMulti(self, arr: list[int], target: int) -> int:
        MOD = 10**9 + 7
        count = Counter(arr)
        keys = sorted(count.keys())
        ans = 0
        
        for i, x in enumerate(keys):
            t = target - x
            j = i
            while j < len(keys):
                y = keys[j]
                z = t - y
                
                if z < y:
                    break
                
                if z in count:
                    if x < y < z:
                        ans += count[x] * count[y] * count[z]
                    elif x == y < z:
                        ans += count[x] * (count[x] - 1) // 2 * count[z]
                    elif x < y == z:
                        ans += count[x] * count[y] * (count[y] - 1) // 2
                    elif x == y == z:
                        ans += count[x] * (count[x] - 1) * (count[x] - 2) // 6
                j += 1
                
        return ans % MOD