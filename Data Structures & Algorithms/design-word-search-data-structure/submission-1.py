# Design a data structure that supports adding new words and searching for existing words.

class TrieNode:
    def __init__(self) -> None:
        self.children = {}
        self.is_end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.is_end = True

    def search(self, word: str) -> bool:
        def dfs(j: int, root: TrieNode) -> bool:
            curr = root
            for i in range(j, len(word)):
                ch = word[i]
                if ch == ".":
                    for child in curr.children.values():
                        if dfs(i + 1, child):
                            return True
                    return False
                else:
                    if ch not in curr.children:
                        return False
                    curr = curr.children[ch]
            return curr.is_end

        return dfs(0, self.root)


# Pattern: Trie + Backtracking DFS on Wildcard "." (Hybrid Iterative/Recursive Search)
# Time: O(L) no dots | Worst-case O(26^D * L) where D = number of dots (typically capped low)
# Space: O(total characters inserted) trie + O(L) call stack for dots