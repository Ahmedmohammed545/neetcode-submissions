class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dict = {}
    
        for num in nums:
            for start, els in dict.items():
                if num + 1 in els or num -1 in els or num in els :
                    dict[start].append(num) 
                
            else: dict[num] = [num]
        
        print(dict)

        big = -1
        for c,le in dict.items():
            if len(le) > big:
                big = len(le) 

        return big

    

            

        