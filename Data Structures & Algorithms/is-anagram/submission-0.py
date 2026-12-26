class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = 0
        for el in s:
            if el in t:
                t.remove(el)

                count+=1
        if count == len(s):
            return True 
