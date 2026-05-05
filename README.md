# CSF303_prac6

## Reflections
### Reflection 1 — Basic Trie

Implementing the basic Trie gave me a clear understanding of how prefix sharing works in string storage. The key insight was that a Trie does not store words as whole strings — instead, each character occupies its own node, and words that share a prefix literally share nodes in memory. The is_end flag was something I initially underestimated, but I realized it is critical for distinguishing stored words from mere prefixes. The deletion operation was the most challenging because it requires a recursive approach — you cannot simply unmark is_end; you must also clean up nodes that are no longer needed. The recursive _delete function taught me how to reason about the state of a subtree before making changes at the parent level. Overall, a Trie is an elegant trade-off: it uses more memory than a hash map, but gives O(L) prefix search which a hash map cannot do efficiently.

![alt text](assets/image1.png)

### Reflection 2 — PATRICIA Trie

The PATRICIA (Practical Algorithm To Retrieve Information Coded In Alphanumeric) Trie was significantly more complex than the basic Trie. Its core optimization is that it eliminates one-child nodes by storing bit-position indices instead of characters, and uses back-edges (nodes that point upward or to themselves) to mark where actual keys are stored. The most difficult part was understanding that the search algorithm follows bit decisions downward but must verify the result at the end because the back-edge could point anywhere. Deletion was especially tricky — rather than removing the node directly, you copy the parent's key into the target node and remove the parent, preserving the structure of the bit-test tree. PATRICIA tries are ideal for sparse datasets or binary data (like IP addresses), where a standard trie would waste space on long chains of single-child nodes.

![alt text](assets/image.png)

### Reflection 3 — Manacher's Algorithm

Manacher's algorithm was the most intellectually satisfying of the three to implement. The naive palindrome check is O(n²), and the challenge is reducing it to O(n) without losing correctness. The transformation step — inserting # between characters — elegantly collapses the odd/even palindrome distinction into a single case. The core insight, the mirror trick, exploits the symmetry of palindromes: if you are inside a known palindrome, your mirror image gives you a free head start. The min(r - i, p[mirror]) line captures three cases in one expression. What I found most satisfying is the proof of linear time: the right boundary r only ever increases, so the total number of expansion steps across all iterations is bounded by n. This is a beautiful example of amortized analysis — individual steps can vary, but the total work is guaranteed to be O(n).

![alt text](assets/image2.png)