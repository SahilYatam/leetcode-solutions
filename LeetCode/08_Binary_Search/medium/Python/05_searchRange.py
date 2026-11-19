# 34. Find First and Last Position of Element in Sorted Array

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        left = 0
        right = len(nums) - 1

        first = -1
        last = -1

        # Find first occurrence
        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
            else:
                right = mid - 1
                first = mid

        # Find last occurrence
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
                last = mid

        return [first, last]

sol = Solution()

nums = [5,7,7,8,8,10]
target = 8
# Output: [3,4]

# nums = [5,7,7,8,8,10]
# target = 6
# Output: [-1,-1]

print(sol.searchRange(nums, target))


