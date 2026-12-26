class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = {}
        for el in strs:
            l = str(sorted(el))
            if l in ans:
                ans[l].append(el) 
            
            else:
                ans[l] = [el]

        print(list(ans.values()))        
        
        return ans.values()

        