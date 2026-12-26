class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if k  >= len(s) -1:
            return len(s) 

        count = {}

        l,r = 0,1 
        n = 0 
        for i in range(len(s)):
            count[s[i]] = count.get(s[i], 0) + 1
        

            n = max(n, r-l + 1)

            if r - l + 1 - max(count.values()) <=k:
                r += 1
            else: 
                l+= 1
            
            

        print(count)
        

        return n
