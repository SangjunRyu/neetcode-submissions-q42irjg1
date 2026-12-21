class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        cnt = 0
        hash_set = set()

        for right in range(len(s)):
            while s[right] in hash_set:
                hash_set.remove(s[left])
                left += 1
            hash_set.add(s[right])
            cnt = max(cnt, right-left+1)
        return cnt
