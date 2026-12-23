class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        ans = 0
        total = 0

        for i, ch in enumerate(s):
            total += i - last.get(ch, -1)
            ans += total
            last[ch] = i

        return ans
        