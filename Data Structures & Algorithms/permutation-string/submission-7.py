class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        org1 = {}
        for i in s1:
            org[i] = org.get(i,0) + 1 
        
        l = 0 
        print(org)
        for i in range(len(s2)):
            
            if s2[i] not in org: 
                org = org1
                l+=1 
                continue
            
            org[s2[i]] -= 1

            if all(x == 0 for x in org.values()):
                return True
    

        return False