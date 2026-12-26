class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        org = {}
        for i in s1:
            org[i] = org.get(i,0) + 1
        
        l = 0 
        for i in range(len(s2)):
            print(s2[i] not in org)
            if s2[i] not in org: 
                l+=1 
                pass 
            
            org[s2[i]] -= 1

            if all(x == 0 for x in org.values()):
                return True
    

        return False