


class TrieNode:
    def __init__(self, val=-1, isEnd=False):
        self.children = {}
        self.isEnd = isEnd

        
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        
        curr.isEnd = True
        

    def search(self, word: str) -> bool:
        return self.dfs(word, 0, self.root)

    def dfs(self, word, idx, curr):
        if not curr:
            return False

        if idx >= len(word):
            return curr.isEnd

        c = word[idx]
        
        if not c == ".":
            if c not in curr.children:
                return False
            
            return self.dfs(word, idx+1, curr.children[c])

        for c in curr.children:
            if self.dfs(word, idx+1, curr.children[c]):
                return True
            
        return False

        
