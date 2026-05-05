def manacher(s):
    t = '#' + '#'.join(s) + '#'
    n = len(t)

    p = [0] * n     
    c = 0           
    r = 0           

    for i in range(n):
        mirror = 2 * c - i          

        if i < r:                   
            p[i] = min(r - i, p[mirror])  


        left  = i - p[i] - 1
        right = i + p[i] + 1
        while left >= 0 and right < n and t[left] == t[right]:
            p[i] += 1
            left  -= 1
            right += 1


        if i + p[i] > r:
            c = i
            r = i + p[i]

    return p, t


def longest_palindrome(s):
    if not s:
        return ""

    p, t = manacher(s)


    max_len, center = max((v, i) for i, v in enumerate(p))


    start = (center - max_len) // 2
    return s[start : start + max_len]


def count_palindromic_substrings(s):
    p, _ = manacher(s)
    return sum((v + 1) // 2 for v in p)


# ── DEMO ────────────────────────────────────────────────────
if __name__ == "__main__":
    test_cases = ["abacaba", "racecar", "abcd", "aabbaa", "a"]

    for s in test_cases:
        lp    = longest_palindrome(s)
        count = count_palindromic_substrings(s)
        print(f"Input: {s!r:12}  Longest palindrome: {lp!r:12}  Palindrome count: {count}")