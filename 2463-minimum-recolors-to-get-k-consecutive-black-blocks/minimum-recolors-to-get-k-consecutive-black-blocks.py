class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        n = len(blocks)
        recolor = w = blocks[:k].count("W")
        for i in range(n-k):
            w += (blocks[i+k] == "W")-(blocks[i]=="W")
            recolor = min(recolor,w)
        return recolor
            