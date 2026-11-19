# 239. Sliding Window Maximum

from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        output = []
        q = deque()

        left = 0
        right = 0

        while right < len(nums):
            # pop smaller values from back of the q
            while q and nums[q[-1]] < nums[right]:
                q.pop()

            # store index
            q.append(right)

            # remove indices outside the current window
            if q[0] < left:
                q.popleft()

            # add the max value once the window is complete
            if (right + 1) >= k:
                output.append(nums[q[0]])

                left += 1

            right += 1

        return output        


sol = Solution()

nums = [1,3,-1,-3,5,3,6,7]
k = 3
# Output: [3,3,5,5,6,7]

# nums = [1]
# k = 1
# Output: [1]

print(sol.maxSlidingWindow(nums, k))

