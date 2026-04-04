class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ch_s = {}
        ch_t = {}

        if len(s) != len(t):
            return False
        else:
            length = len(s)

        for i in range(length):
            if s[i] not in ch_s:
                ch_s[s[i]] = 1
            else:
                ch_s[s[i]] += 1

            if  t[i] not in ch_t:
                ch_t[t[i]] = 1
            else:
                ch_t[t[i]] += 1
        
        for c in ch_s:
            if c in ch_t:
                if ch_s[c] != ch_t[c]:
                    return False
            else:
                return False
        return True