class PATRICIANode:
    def __init__(self, key=None, bit=-1):
        self.key = key          # full string stored at this node
        self.bit = bit          # bit position this node tests
        self.left = self        # left child (bit=0), points to self initially
        self.right = self       # right child (bit=1), points to self initially


def get_bit(key, pos):
    """Return the bit at position pos in key (MSB-first across all chars)."""
    char_index = pos // 8      # which character
    bit_index  = 7 - (pos % 8) # which bit within that character (MSB first)
    if char_index >= len(key):
        return 0               # treat beyond-end as 0
    return (ord(key[char_index]) >> bit_index) & 1


def first_differing_bit(k1, k2):
    """Find the first bit position where two strings differ."""
    max_len = max(len(k1), len(k2)) * 8
    for i in range(max_len):
        if get_bit(k1, i) != get_bit(k2, i):
            return i
    return max_len              # strings are identical


class PATRICIATrie:
    def __init__(self):
        self.head = None        # head node; None means empty trie

    # ── SEARCH ──────────────────────────────────────────────
    def search(self, key):
        if self.head is None:
            return None         # empty trie

        node = self.head
        # follow branch bits downward until a back-edge
        prev_bit = -1
        while node.bit > prev_bit:
            prev_bit = node.bit
            if get_bit(key, node.bit) == 0:
                node = node.left
            else:
                node = node.right

        # node.key is our candidate — verify exact match
        if node.key == key:
            return node.key
        return None

    # ── INSERT ──────────────────────────────────────────────
    def insert(self, key):
        if self.head is None:
            # first node: points to itself on the left (bit -1 trick)
            node = PATRICIANode(key=key, bit=-1)
            node.left = node
            self.head = node
            return

        # search to find the closest existing key
        found = self.search(key)
        if found == key:
            return              # already exists, nothing to do

        # find where this key first differs from the closest key
        closest = self._find_closest(key)
        diff_bit = first_differing_bit(key, closest.key)

        # walk from head to find correct insertion point
        prev = None
        curr = self.head
        prev_bit = -1

        while curr.bit > prev_bit and curr.bit < diff_bit:
            prev_bit = curr.bit
            prev = curr
            if get_bit(key, curr.bit) == 0:
                curr = curr.left
            else:
                curr = curr.right

        # create new node
        new_node = PATRICIANode(key=key, bit=diff_bit)
        if get_bit(key, diff_bit) == 0:
            new_node.left  = new_node  # points to itself
            new_node.right = curr
        else:
            new_node.left  = curr
            new_node.right = new_node  # points to itself

        # attach new node into the trie
        if prev is None:
            self.head = new_node
        else:
            if get_bit(key, prev.bit) == 0:
                prev.left  = new_node
            else:
                prev.right = new_node

    def _find_closest(self, key):
        """Follow bits to the back-edge node (closest match)."""
        node = self.head
        prev_bit = -1
        while node.bit > prev_bit:
            prev_bit = node.bit
            if get_bit(key, node.bit) == 0:
                node = node.left
            else:
                node = node.right
        return node

    # ── DELETE ──────────────────────────────────────────────
    def delete(self, key):
        if self.head is None:
            return

        # find the node to delete and its parent
        parent   = None
        prev     = None
        curr     = self.head
        prev_bit = -1

        while curr.bit > prev_bit:
            prev_bit = curr.bit
            prev = parent
            parent = curr
            if get_bit(key, curr.bit) == 0:
                curr = curr.left
            else:
                curr = curr.right

        if curr.key != key:
            return              # key not in trie

        if curr == self.head:
            self.head = None    # deleting the only node
            return

        # replace curr's key with parent's key, then remove parent
        curr.key = parent.key

        grand = prev
        if grand is None:
            # parent is head; reroute head
            if parent.left == curr:
                self.head = parent.right
            else:
                self.head = parent.left
        else:
            if get_bit(parent.key, grand.bit) == 0:
                if parent.left == curr:
                    grand.left = parent.right
                else:
                    grand.left = parent.left
            else:
                if parent.left == curr:
                    grand.right = parent.right
                else:
                    grand.right = parent.left


# ── DEMO ────────────────────────────────────────────────────
if __name__ == "__main__":
    pt = PATRICIATrie()

    words = ["apple", "app", "apt", "bat", "ball"]
    for w in words:
        pt.insert(w)
    print("Inserted:", words)

    print("\n-- Search --")
    print("search('app')  :", pt.search("app"))    # app
    print("search('bat')  :", pt.search("bat"))    # bat
    print("search('xyz')  :", pt.search("xyz"))    # None

    print("\n-- Delete --")
    pt.delete("app")
    print("After deleting 'app':")
    print("search('app')   :", pt.search("app"))   # None
    print("search('apple') :", pt.search("apple")) # apple