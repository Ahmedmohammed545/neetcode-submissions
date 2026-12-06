
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}

        for el in nums:
            if el in freq:
                freq[el] += 1
            else:
                freq[el] = 1

        bucket = [[] for _ in range(len(nums) + 1)]

        for el, count in freq.items():
            bucket[count].append(el)

        result = []

        for i in range(len(bucket) - 1, 0, -1):
            for el in bucket[i]:
                result.append(el)

                if len(result) == k:
                    return result
