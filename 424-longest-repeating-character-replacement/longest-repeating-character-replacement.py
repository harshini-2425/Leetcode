class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = [0]*(26)
        n = len(s)
        maxlen = 0
        maxfreq = 0
        left = right = 0
        for right in range(n):
            freq[ord(s[right])-ord("A")] += 1
            maxfreq = max(maxfreq,freq[ord(s[right])-ord("A")])
            if (right-left+1)-maxfreq > k:
                freq[ord(s[left])-ord("A")] -= 1
                left += 1
            maxlen = max(maxlen,right-left+1)
        return maxlen

        