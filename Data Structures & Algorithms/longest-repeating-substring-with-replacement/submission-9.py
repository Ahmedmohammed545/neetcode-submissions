class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        count = {}
        l = 0 

        for r in range(len(s)):
            count[r] = 1 + count.get(s[r], 0)
            print(count)

            win_len = r - l + 1

            if win_len - max(count.values()) > k:
                count[s[l]] -=1
                l += 1
        
        return max(res, win_len)
