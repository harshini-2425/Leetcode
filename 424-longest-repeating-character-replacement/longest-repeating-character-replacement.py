class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counter = [0]*26
        maxfreq = longest = left = diff= 0
        for c in s:
            ch = ord(c)
            counter[ch-ord("A")] += 1
            if maxfreq < counter[ch-ord("A")]:
                maxfreq += 1
                longest += 1
            elif diff == k:
                counter[ord(s[left])-ord("A")] -= 1
                left += 1
            else:
                diff += 1
                longest += 1
        return longest