class Solution:
    def topKFrequent(self, nums, k):
        table = defaultdict(int)

        for num in nums:
            table[num] += 1

        result = sorted(table.items(), key=lambda x: x[1], reverse=True)

        return [num for num, _ in result[:k]]
