class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        hash_map = {}
        hash_map2 = {}
        
        for c in s1:
            hash_map[c] = hash_map.get(c, 0) + 1

        for right in range(len(s2)):
            c = s2[right]
            hash_map2[c] = hash_map2.get(c, 0) + 1

            if right - left + 1 > len(s1):
                hash_map2[s2[left]] -= 1

                if hash_map2[s2[left]] == 0:
                    del hash_map2[s2[left]]   
                left += 1

            if hash_map == hash_map2:
                return True
            # print(hash_map2)
        return False