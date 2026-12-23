
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        org = {}
        for i in s1:
            org[i] = org.get(i, 0) + 1

        org1 = org.copy()

        l = 0

        for i in range(len(s2)):

            if s2[i] not in org:
                org = org1.copy()
                l = i + 1
                continue

            org[s2[i]] -= 1

            while org[s2[i]] < 0:
                org[s2[l]] += 1
                l += 1

            if all(x == 0 for x in org.values()):
                return True

        return False

        # not done yet okay ??
