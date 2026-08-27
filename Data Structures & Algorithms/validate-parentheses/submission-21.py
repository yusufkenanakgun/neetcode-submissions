class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {'(': ')', '[': ']', '{': '}'}
        l = []
        for i, ch in enumerate(s):
            if ch in pairs:
                l.append(pairs[ch])
            else:
                if not l:
                    return False
                if l.pop() != ch:
                    return False
        return len(l) == 0