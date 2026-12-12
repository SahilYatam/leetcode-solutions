# 4. Median of Two Sorted Arrays


class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # If nums1 length is greater then switch them so that nums1 is smaller than nums2
        if len(nums1) > len(nums2):
            return self.findMedianSortedArrays(nums2, nums1)

        x = len(nums1)
        y = len(nums2)

        left = 0
        right = x

        while left <= right:
            partitionX = left + (right - left) // 2
            partitionY = (x + y + 1) // 2 - partitionX

            # If partitionX is 0 it means nothing is there on left side, Use -Infinity for maxLeftX
            # If partitionX is length of input then there is nothing on right side, Use +Infinity for minRightX
            maxLeftX = float("-inf") if partitionX == 0 else nums1[partitionX - 1]
            minRightX = float("inf") if partitionX == x else nums1[partitionX]

            maxLeftY = float("-inf") if partitionY == 0 else nums2[partitionY - 1]
            minRightY = float("inf") if partitionY == y else nums2[partitionY]

            if maxLeftX <= minRightY and maxLeftY <= minRightX:
                # We have partitioned array at correct place
                # Now get max of left element and min of right element to get the median in case of even length combined array length
                # Or get max of left for odd length combined array size
                if (x + y) % 2 == 0:
                    return (max(maxLeftX, maxLeftY) + min(minRightX, minRightY)) / 2
                else:
                    return max(maxLeftX, maxLeftY)

            elif maxLeftX > minRightY:
                # We are too far on right side for partitionX, Go on left side
                right = partitionX - 1
            else:
                # We are too far on left side for partitionX, Go on right side
                left = partitionX + 1
        
        raise ValueError("Input arrays must be sorted")


sol = Solution()
nums1 = [1, 3]
nums2 = [2]

nums3 = [1, 2]
nums4 = [3, 4]

print(sol.findMedianSortedArrays(nums1, nums2))  # 2.00000
print(sol.findMedianSortedArrays(nums3, nums4))  # 2.50000
