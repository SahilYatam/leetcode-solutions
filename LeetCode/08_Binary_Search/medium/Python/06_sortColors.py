# 75. Sort Colors

# Dutch National Flag (DNF) algorithm
class Solution:
    def sortColors(self, nums: list[int]) -> list[int]:
        low = 0
        mid = 0
        high = len(nums) - 1

        while mid <= high:
            if nums[mid] == 0:
                temp = nums[low]
                nums[low] = nums[mid]
                nums[mid] = temp

                low += 1
                mid += 1

            elif nums[mid] == 1:
                mid += 1

            else:
                temp = nums[high]
                nums[high] = nums[mid]
                nums[mid] = temp

                high -= 1

        return nums


sol = Solution()

nums = [2,0,2,1,1,0]
# Output: [0,0,1,1,2,2]


print(sol.sortColors(nums))

