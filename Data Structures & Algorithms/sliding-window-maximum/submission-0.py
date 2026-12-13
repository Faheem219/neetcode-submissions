from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        left = 0
        right = 0
        queue = deque()
        res = []

        while right < len(nums):
            while queue and nums[queue[-1]] < nums[right]:
                queue.pop()
            queue.append(right)
                
            if left > queue[0]:
                queue.popleft()

            if (right + 1) >= k:
                res.append(nums[queue[0]])
                left += 1

            right += 1

        return res