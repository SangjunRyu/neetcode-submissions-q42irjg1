class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hash_set = set(nums)
        result = 0

        for i in hash_set:
            if i-1 not in hash_set:
                cnt = 1
                curr = i
                while curr+1 in hash_set:
                    cnt += 1
                    curr += 1
                result = max(result, cnt)
        
        return result