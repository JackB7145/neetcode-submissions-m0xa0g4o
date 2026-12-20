from functools import cache

class TrieNode:
    def __init__(self):
        self.isEnd = False
        self.children = {}

class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        root = TrieNode()
        for word in dictionary:
            curr = root
            for c in word:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.isEnd = True

        n = len(s)

        @cache
        def dp(i):
            if i == n:
                return 0
            res = 1 + dp(i + 1)          # option 1: s[i] is extra
            curr = root
            for j in range(i, n):        # option 2: match a word s[i..j]
                if s[j] not in curr.children:
                    break
                curr = curr.children[s[j]]
                if curr.isEnd:
                    res = min(res, dp(j + 1))
            return res

        return dp(0)