# 31. Next Permutation

class Solution:
    def reverse(self, nums: list[int], left: int, right: int) -> None:
        while left < right:
            temp = nums[left]
            nums[left] = nums[right]
            nums[right] = temp

            left += 1
            right -= 1

    def nextPermutation(self, nums: list[int]) -> list[int]:
        idx = -1
        n = len(nums)

        # Find the pivot
        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                idx = i
                break

        # If no pivot exists, reverse the entire array
        if idx == -1:
            self.reverse(nums, 0, n - 1)
            return nums

        # Find the successor and swap it with the pivot
        for i in range(n - 1, idx, -1):
            if nums[i] > nums[idx]:
                temp = nums[i]
                nums[i] = nums[idx]
                nums[idx] = temp

                break

        # Reverse the suffix

        self.reverse(nums, idx + 1, n - 1)

        return nums


# nums = [1,2,3]
# Output: [1,3,2]

# nums = [3,2,1]
# Output: [1,2,3]
nums = [1,3,2]

sol = Solution()
print(sol.nextPermutation(nums))