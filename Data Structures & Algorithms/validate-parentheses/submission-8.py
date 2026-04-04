class Solution:
    def isValid(self, s: str) -> bool:
        space = []
        l = {'(': 1, '{': 2, '[': 3}
        r = {')': 1, '}': 2, ']': 3}
        for c in s:
            if c in l.keys():
                space.append(c)
            elif len(space) > 0:
                top = space.pop()
                if l[top] != r[c]:
                    return False
            else:
                return False
        if not space:
            return True
        else:
            return False
                
