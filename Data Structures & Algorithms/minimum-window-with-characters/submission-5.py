from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l = 0
        ans = Counter(t)
        smallestWindow = (0, float('inf'))  # sentinel: no window found yet
        mp = {}

        def isValid(mp, ans):
            for c, count in ans.items():
                if mp.get(c, 0) < count:
                    return False
            return True

        for r in range(len(s)):
            if s[r] in ans:
                mp[s[r]] = mp.get(s[r], 0) + 1

            while isValid(mp, ans):
                if smallestWindow[1] - smallestWindow[0] > r - l:
                    smallestWindow = (l, r)

                if s[l] in ans:
                    mp[s[l]] -= 1
                    if not mp[s[l]]:
                        del mp[s[l]]

                l += 1

        if smallestWindow[1] == float('inf'):
            return ""
        return s[smallestWindow[0]:smallestWindow[1] + 1]