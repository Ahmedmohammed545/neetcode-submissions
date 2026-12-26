class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        org = {}
        for i in s1:
            org[s1[i]] = org.get(s1[i],0) + 1
        
        l = 0 
        for i in range(len(s2)):
            if s2[i] not in org: 
                l+=1 
                pass 
            
            org[s[i]] -= 1

            if all(x == 0 for x in org.values()):
                return True
    

        return False