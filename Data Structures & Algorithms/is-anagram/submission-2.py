class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s = list(s).sort()
        t = list(t).sort()
        if s == t:
            return True
        
        else:
            return False