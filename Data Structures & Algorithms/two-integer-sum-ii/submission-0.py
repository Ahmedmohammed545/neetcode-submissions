class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        dict = {}
        for i in range( len(numbers)):
            cur = numbers[i]
            if target - cur in dict:
                return [dict[target-cur], i] 
            
            dict[cur] = i 
        