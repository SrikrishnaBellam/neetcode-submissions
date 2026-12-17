class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = {}
        if len(s) != len(t): return False
        for c in s:
            if c not in seen:
                seen[c] = 1
            else:
                seen[c] += 1
        
        # for c in t:
        #     if c not in seen or seen[c] < 0:
        #         return False
        #     seen[c] -= 1
        for c in t:
            if c not in seen:
                return False
            seen[c] -= 1
            if seen[c] < 0: return False
        # for key in seen:
        #     if seen[key] != 0:
        #         return False
        return True