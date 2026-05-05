# CSF303_prac6

## Reflections
### Reflection 1 — Basic Trie

Implementing a basic Trie helped me understand how prefix sharing works in storing strings. Instead of storing full words, a Trie stores each character in separate nodes, and words with the same prefix share those nodes.

I learned that the is_end flag is important because it shows where a complete word ends. Deletion was the hardest part since it needs recursion to remove unused nodes properly.

Overall, a Trie uses more memory than a hash map, but it allows very fast prefix searching in O(L) time.

![alt text](assets/image1.png)

### Reflection 2 — PATRICIA Trie

The PATRICIA Trie was much harder to understand than a basic Trie. It saves memory by removing unnecessary single-child nodes and using bit positions instead of storing characters.

The search process was tricky because it follows bits step by step and then checks the final result to make sure the correct key was found. Deletion was also difficult since it removes nodes carefully without breaking the tree structure.

PATRICIA Tries are useful for sparse data or binary data like IP addresses because they use less space than normal Tries.

![alt text](assets/image2.png)


### Reflection 3 — Manacher's Algorithm

Manacher’s algorithm was very interesting to implement because it finds palindromes in O(n) time instead of O(n²). The trick of adding `#` between characters makes odd and even length palindromes easier to handle in the same way.

The best part was the “mirror trick,” where information from one side of a palindrome helps find the other side faster. I also learned how the algorithm stays linear because the right boundary only moves forward, so the total work stays limited.

Overall, it is a smart and efficient algorithm that shows how optimization can greatly improve performance.


![alt text](assets/image.png)