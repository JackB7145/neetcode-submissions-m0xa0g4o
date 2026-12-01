from collections import Counter, deque

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        ans = Counter(t)
        smallestWindow = (0, float('inf'))  # sentinel: no window found yet
        mp = {}
        q = deque()  # indices of chars in s that appear in t

        def isValid(mp, ans):
            for c, count in ans.items():
                if mp.get(c, 0) < count:
                    return False
            return True

        for r in range(len(s)):
            if s[r] not in ans:
                continue

            q.append(r)
            mp[s[r]] = mp.get(s[r], 0) + 1

            while isValid(mp, ans):
                l = q[0]  # tightest left edge for this window
                if smallestWindow[1] - smallestWindow[0] > r - l:
                    smallestWindow = (l, r)

                mp[s[l]] -= 1
                if not mp[s[l]]:
                    del mp[s[l]]
                q.popleft()  # jump straight to the next relevant char

        if smallestWindow[1] == float('inf'):
            return ""
        return s[smallestWindow[0]:smallestWindow[1] + 1]