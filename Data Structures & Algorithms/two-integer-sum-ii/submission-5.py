class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            x = numbers[i]
            start = i+1
            end = len(numbers)-1

            while start <= end:
                mid = (start + end) // 2
                if x + numbers[mid] == target:
                    return [i+1, mid+1]
                elif x + numbers[mid] > target:
                    end = mid-1
                else:
                    start = mid+1
            
