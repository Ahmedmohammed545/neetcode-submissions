class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        freq = {}
        result = []
        for el in nums:
            if el in freq:
                freq[el] += 1
            else:
                freq[el] = 1
        print(freq)
    
        bucket = [[]* i for i in range(len(freq)+1)]
        print(bucket)
        for i in range(len(bucket)-1, 0, -1):
            bucket[i].append(freq[i])

        for i in range(len(bucket) -1, 0, -1):
            for el in bucket[i]:

                result.append(el)
            if len(result) == k:
                return result         
        