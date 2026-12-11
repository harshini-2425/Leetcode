class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        n = len(blocks)
        cw = 0
        ans = float('inf')
        for i in range(n):
            if blocks[i] == "W":
                cw +=1
            if i == k-1:
                ans = cw
            if i>=k:
                if blocks[i-k] == "W":
                    cw -= 1
                ans = min(ans,cw)
        return ans
            