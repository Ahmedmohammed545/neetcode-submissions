
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dict = {}

        for i in range(len(s)):
            dict[i] = ""

            for j in range(i, len(s)):
                if s[j] not in dict[i]:
                    dict[i] += s[j]
                else:
                    break

        best = 0

        for k in dict:
            if len(dict[k]) > best:
                best = len(dict[k])

        return best
