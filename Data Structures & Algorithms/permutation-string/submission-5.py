class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        ans = Counter(s1)

        l = 0
        mp = {}
        for r in range(len(s2)):
            mp[s2[r]] = mp.get(s2[r], 0) + 1
            while r-l+1 > len(s1):
                mp[s2[l]] -= 1
                if not mp[s2[l]]:
                    del mp[s2[l]]
                l += 1

            if mp == ans:
                return True
        
        return False