class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if k >= len(s) - 1:
            return len(s)

        count = {}
        l = 0
        n = 0

        for i in range(len(s)):
            count[s[i]] = count.get(s[i], 0) + 1

            if i - l + 1 - max(count.values()) <= k:
                pass
            else:
                count[s[l]] -= 1
                l += 1

            n = max(n, i - l + 1)

        return n