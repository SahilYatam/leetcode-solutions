// 41. First Missing Positive

/**
 * @param {number[]} nums
 * @return {number}
 */
const firstMissingPositive = function (nums) {
    for (let i = 0; i < nums.length; i++) {
        if (nums[i] < 0) {
            nums[i] = 0;
        }
    }

    for (let i = 0; i < nums.length; i++) {
        let val = Math.abs(nums[i]);

        if (1 <= val <= nums.length) {
            if (nums[val - 1] > 0) {
                nums[val - 1] *= -1;
            } else if (nums[val - 1] === 0) {
                nums[val - 1] = -1 * (nums.length + 1);
            }
        }
    }

    for (let i = 1; i < nums.length + 1; i++) {
        if (nums[i - 1] >= 0) {
            return i;
        }
    }

    return nums.length + 1;
};

// let nums = [1, 2, 0];
// Output: 3

let nums = [3,4,-1,1]
// Output: 2

console.log(firstMissingPositive(nums));
