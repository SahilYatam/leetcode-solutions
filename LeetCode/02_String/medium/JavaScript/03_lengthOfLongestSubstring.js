// 3. Longest Substring Without Repeating Characters

/**
 * @param {string} s
 * @return {number}
 */
const lengthOfLongestSubstring = function(s) {
    let set = new Set();

    let left = 0;
    let maxLen = 0;

    for(let right = 0; right < s.length; right++){
        let rightChar = s[right];

        while(set.has(rightChar)){
            let leftChar = s[left];
            set.delete(leftChar);

            left++
        }
        
        set.add(rightChar);

        let currentLen = right - left + 1;
        maxLen = Math.max(maxLen, currentLen);
    }

    return maxLen;
};

console.log(lengthOfLongestSubstring("abcabcbb")); // 3
console.log(lengthOfLongestSubstring("bbbbbb")); // 1
console.log(lengthOfLongestSubstring("pwwkew")); // 3
console.log(lengthOfLongestSubstring("")); // 0

