class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        table = defaultdict()
        for num in nums:
            if num not in table:
                table[num] = 1
            else:
                table[num] += 1
        
        result = sorted(table.items(), key = lambda x: x[1], reverse=True)
        key = [k for k, _ in result]
        return key[:k]
