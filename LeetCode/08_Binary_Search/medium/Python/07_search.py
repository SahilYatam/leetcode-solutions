# 33. Search in Rotated Sorted Array


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid

            # Check weather left side is sorted
            if nums[left] <= nums[mid]:
                # Check whether the target belongs to the left half
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    # Otherwise, search the right half
                    left = mid + 1

            # Otherwise, identify whether the right half is sorted
            elif nums[mid] <= nums[right]:
                # Check whether the target belongs to the right half
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    # Otherwise, search the left half
                    right = mid - 1

        return -1


sol = Solution()

nums = [4, 5, 6, 7, 0, 1, 2]
target = 0
# Output: 4

# nums = [4, 5, 6, 7, 0, 1, 2]
# target = 3
# Output: -1

print(sol.search(nums, target))
