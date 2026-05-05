def manacher(s):
    t = '#' + '#'.join(s) + '#'
    n = len(t)
    p = [0] * n
    c = r = 0
    for i in range(n):
        if i < r:
            p[i] = min(r - i, p[2 * c - i])
        l, ri = i - p[i] - 1, i + p[i] + 1
        while l >= 0 and ri < n and t[l] == t[ri]:
            p[i] += 1
            l -= 1
            ri += 1
        if i + p[i] > r:
            c, r = i, i + p[i]
    return p, t

def longest_palindrome(s):
    p, _ = manacher(s)
    ml, center = max((v, i) for i, v in enumerate(p))
    start = (center - ml) // 2
    return s[start:start + ml]

def count_palindromes(s):
    p, _ = manacher(s)
    return sum((v + 1) // 2 for v in p)

if __name__ == "__main__":
    for s in ["abacaba", "racecar", "abcd", "aabbaa"]:
        print(f"{s} → longest: {longest_palindrome(s)}, count: {count_palindromes(s)}")