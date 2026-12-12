from collections import Counter

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not nums:
            return False

        hash = Counter(nums)

        if max(hash.values()) > 1:
            return True
        
        return False