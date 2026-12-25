class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mySet = set()
        i = 0
        maxLen = 0
        for j in range(len(s)):
            while s[j] in mySet:
                mySet.remove(s[i])
                i += 1
            mySet.add(s[j])
            maxLen = max(maxLen, j-i+1)
        return maxLen 

        