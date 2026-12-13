from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        refHash = Counter(s1)
        left = 0
        right = len(s1) - 1

        while right < len(s2):
            currHash = Counter(s2[left:right + 1])

            if currHash == refHash:
                return True

            left += 1
            right += 1
        
        return False
        