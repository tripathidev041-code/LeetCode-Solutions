class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        
        if len(freq) <= k:
            return 0
        
        counts = sorted(freq.values())
        
        ans = 0
        for i in range(len(freq) - k):
            ans += counts[i]
        
        return ans
        