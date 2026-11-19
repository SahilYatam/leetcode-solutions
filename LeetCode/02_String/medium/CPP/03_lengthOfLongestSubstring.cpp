// 3. Longest Substring Without Repeating Characters

#include <iostream>
#include <unordered_set>
#include <string>
#include <algorithm>
using namespace std;


class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        unordered_set<char> set;

        int left = 0;
        int maxLen = 0;

        for (int right = 0; right < s.length(); right++) {
            char rightChar = s[right];

            while (set.count(rightChar)) {
                char leftChar = s[left];
                set.erase(leftChar);
                left++;
            }

            set.insert(rightChar);

            int currentLen = right - left + 1;
            maxLen = max(maxLen, currentLen);
        }

        return maxLen;
    }
};

int main(){
    Solution sol;
    
    cout << sol.lengthOfLongestSubstring("abcabcbb") << endl;
    cout << sol.lengthOfLongestSubstring("bbbbb") << endl;

    return 0;
}