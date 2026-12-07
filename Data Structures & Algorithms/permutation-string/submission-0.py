
from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        window_size = len(s1)

        s1_count = Counter(s1)
        window_count = Counter(s2[:window_size])

        if s1_count == window_count:
            return True

        for r in range(window_size, len(s2)):
            # Add the new character
            window_count[s2[r]] += 1

            # Remove the character leaving the window
            left_char = s2[r - window_size]
            window_count[left_char] -= 1

            # Check if the frequencies match
            if s1_count == window_count:
                return True

        return False
