from collections import Counter

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not nums:
            return False

        hash = Counter(nums)

        if max(hash.values()) > 1:
            return True
        
        return False

"""
# Alternate Solution

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashSet = set()

        for n in nums:
            if n in hashSet:
                return True
            
            hashSet.add(n)
        
        return False
"""