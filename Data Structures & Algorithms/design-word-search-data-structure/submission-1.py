class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        
    def search(self, word: str) -> bool:
        node = self.root

        def dfs(i, curr):
            if i == len(word):
                if curr.is_end == True:
                    return True
                return False

            if word[i] == '.':
                for child in curr.children:
                    if dfs(i + 1, curr.children[child]):
                        return True
                return False
            else:
                if word[i] not in curr.children:
                    return False
                return dfs(i + 1, curr.children[word[i]])
        
        return dfs(0, node)

        
