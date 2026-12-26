class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        groups = {}

        for num in nums:
            matching = []

            for start, els in groups.items():
                if num + 1 in els or num - 1 in els or num in els:
                    matching.append(start)

            if not matching:
                groups[num] = [num]

            else:
                first = matching[0]
                groups[first].append(num)

                for start in matching[1:]:
                    groups[first].extend(groups[start])
                    del groups[start]

        big = 0

        for c, le in groups.items():
            big = max(big, len(set(le)))

        return big