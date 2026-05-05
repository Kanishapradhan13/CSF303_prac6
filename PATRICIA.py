class Node:
    def __init__(self, key=None, bit=-1):
        self.key = key
        self.bit = bit
        self.left = self
        self.right = self

def get_bit(key, pos):
    ci = pos // 8
    bi = 7 - (pos % 8)
    if ci >= len(key):
        return 0
    return (ord(key[ci]) >> bi) & 1

def diff_bit(k1, k2):
    for i in range(max(len(k1), len(k2)) * 8):
        if get_bit(k1, i) != get_bit(k2, i):
            return i
    return max(len(k1), len(k2)) * 8

class PATRICIA:
    def __init__(self):
        self.head = None

    def _walk(self, key):
        node, pb = self.head, -1
        while node.bit > pb:
            pb = node.bit
            node = node.left if get_bit(key, node.bit) == 0 else node.right
        return node

    def search(self, key):
        if not self.head:
            return None
        n = self._walk(key)
        return n.key if n.key == key else None

    def insert(self, key):
        if not self.head:
            n = Node(key, -1)
            n.left = n
            self.head = n
            return
        if self.search(key):
            return
        closest = self._walk(key)
        db = diff_bit(key, closest.key)
        prev, curr, pb = None, self.head, -1
        while curr.bit > pb and curr.bit < db:
            pb = curr.bit
            prev = curr
            curr = curr.left if get_bit(key, curr.bit) == 0 else curr.right
        nn = Node(key, db)
        if get_bit(key, db) == 0:
            nn.left, nn.right = nn, curr
        else:
            nn.left, nn.right = curr, nn
        if prev is None:
            self.head = nn
        elif get_bit(key, prev.bit) == 0:
            prev.left = nn
        else:
            prev.right = nn

    def delete(self, key):
        if not self.head:
            return
        prev, parent, curr, pb = None, None, self.head, -1
        while curr.bit > pb:
            pb = curr.bit
            prev = parent
            parent = curr
            curr = curr.left if get_bit(key, curr.bit) == 0 else curr.right
        if curr.key != key:
            return
        if curr == self.head:
            self.head = None
            return
        curr.key = parent.key
        if prev is None:
            self.head = parent.right if parent.left == curr else parent.left
        elif get_bit(parent.key, prev.bit) == 0:
            prev.left = parent.right if parent.left == curr else parent.left
        else:
            prev.right = parent.right if parent.left == curr else parent.left

if __name__ == "__main__":
    pt = PATRICIA()
    for w in ["apple", "app", "apt", "bat", "ball"]:
        pt.insert(w)

    print(pt.search("app"))    # app
    print(pt.search("xyz"))    # None

    pt.delete("app")
    print(pt.search("app"))    # None
    print(pt.search("apple"))  # apple