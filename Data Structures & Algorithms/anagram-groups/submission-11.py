class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}

        for st in strs:
            key = tuple(sorted(st) )
            if key in dic:
                dic[key].append(st)
            else:
                dic[key] = [st]
        
        res = []
        for k in dic:
            res.append(dic[k])
        return res
        