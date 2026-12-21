class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        hash_map = {}

        for c in s1:
            hash_map[c] = hash_map.get(c, 0) + 1

        for left in range(0, len(s2) - len(s1)+1):
            right = left + len(s1)
            hash_map2 = {}
            for c2 in s2[left:right]:
                hash_map2[c2] = hash_map2.get(c2, 0) + 1
            if hash_map == hash_map2:
                return True
            # print(hash_map2)
        return False