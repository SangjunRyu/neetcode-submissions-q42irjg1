class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        for i in range(len(nums)):
            x = 1
            for j in range(len(nums)):
                if j == i:
                    continue
                else:
                    x *= nums[j]
            result.append(x)
        return result
