class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_end

    def starts_with(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return True

    def delete(self, word):
        def _del(node, word, d):
            if d == len(word):
                if not node.is_end:
                    return False
                node.is_end = False
                return len(node.children) == 0
            ch = word[d]
            if ch not in node.children:
                return False
            if _del(node.children[ch], word, d + 1):
                del node.children[ch]
                return len(node.children) == 0 and not node.is_end
            return False
        _del(self.root, word, 0)

if __name__ == "__main__":
    t = Trie()
    for w in ["apple", "app", "apt", "bat", "ball"]:
        t.insert(w)

    print(t.search("app"))        # True
    print(t.search("ap"))         # False
    print(t.starts_with("ba"))    # True

    t.delete("app")
    print(t.search("app"))        # False
    print(t.search("apple"))      # True