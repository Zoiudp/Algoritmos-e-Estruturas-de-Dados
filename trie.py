class TrieNode:
    def __init__(self):
        self.children: dict[str, "TrieNode"] = {}
        self.is_end: bool = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_end

    def delete(self, word: str) -> bool:
        if not self.search(word):
            return False

        def _delete(node: TrieNode, word: str, depth: int) -> bool:
            if depth == len(word):
                node.is_end = False
                return len(node.children) == 0

            ch = word[depth]
            if _delete(node.children[ch], word, depth + 1):
                del node.children[ch]
                return not node.is_end and len(node.children) == 0

            return False

        _delete(self.root, word, 0)
        return True


if __name__ == "__main__":
    t = Trie()

    for word in ["casa", "casaco", "casamento", "cama"]:
        t.insert(word)

    print(t.search("casa"))       # True
    print(t.search("cas"))        # False  — prefixo, não palavra completa
    print(t.search("casaco"))     # True

    t.delete("casaco")
    print(t.search("casaco"))     # False
    print(t.search("casa"))       # True   — não afetado pela deleção
