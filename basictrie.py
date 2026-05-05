class TrieNode:
    def __init__(self):
        self.children = {}      
        self.is_end = False     


class Trie:
    def __init__(self):
        self.root = TrieNode() 


    def insert(self, word):
        node = self.root                    
        for char in word:                   
            if char not in node.children:  
                node.children[char] = TrieNode()  
            node = node.children[char]      
        node.is_end = True                  


    def search(self, word):
        node = self.root                    
        for char in word:                   
            if char not in node.children:  
                return False              
            node = node.children[char]     
        return node.is_end                  


    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True                         


    def delete(self, word):
        def _delete(node, word, depth):
            if depth == len(word):          # reached end of word
                if not node.is_end:
                    return False            # word never existed
                node.is_end = False         # unmark end flag
                return len(node.children) == 0  # safe to delete if leaf

            char = word[depth]
            if char not in node.children:
                return False                # word not found

            should_delete = _delete(node.children[char], word, depth + 1)

            if should_delete:
                del node.children[char]     # remove child node
                return len(node.children) == 0 and not node.is_end

            return False

        _delete(self.root, word, 0)


# ── DEMO ────────────────────────────────────────────────────
if __name__ == "__main__":
    trie = Trie()

    words = ["apple", "app", "apt", "bat", "ball"]
    for w in words:
        trie.insert(w)
    print("Inserted:", words)

    print("\n-- Search --")
    print("search('app')   :", trie.search("app"))    # True
    print("search('apple') :", trie.search("apple"))  # True
    print("search('ap')    :", trie.search("ap"))     # False
    print("search('bat')   :", trie.search("bat"))    # True

    print("\n-- Starts With --")
    print("starts_with('ap')  :", trie.starts_with("ap"))   # True
    print("starts_with('ba')  :", trie.starts_with("ba"))   # True
    print("starts_with('xyz') :", trie.starts_with("xyz"))  # False

    print("\n-- Delete --")
    trie.delete("app")
    print("After deleting 'app':")
    print("search('app')   :", trie.search("app"))    # False
    print("search('apple') :", trie.search("apple"))  # True (still exists)