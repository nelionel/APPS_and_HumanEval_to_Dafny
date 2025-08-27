import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "'''\n// There are n! / (i+1)! * i permutations with decreasing seq length i (i+1 changes) for i <= n!\n// There are n! / (i+1)! permutations for each 1 <= j <= i of position of moved one\n\n// All nonempty things\n+ n*n! * (n*n! + 1) / 2\n\n// Subtract off everything inside one of them\n- n! * n * (n+1) / 2\n\n// Subtract off everything that doesn't include the min-incr\n- sum_{perm i,j} n * (n-i)\n\n// We're left with all words that include at least last of prv -> min-incr, which all have at least one match\n\n// No matches\n+ sum_{i=1..n} n!/(n-i)!\n\n// First match is dist N, doesn't include anything\n// aaa....aaa -> middle part can't all be decreasing\n+ sum_{i=1..n} n! - n!/(n-i)!\n\n// First match is dist N, includes subst\n// aaabxyc   aaac\n// Everything decreasing xycb\n+ sum_{i=1..n-1} n!/(i+1)! * (n-i-1)\n\n// First match is dist N, includes min-incr -> is unique, already counted\n\n// First match is < N -> either came from min-incr or from subst\n// You can distinguish because match..match includes everything smaller or everything smaller minus one of them\n// Ending at min-incr gives unique thing\n\n// How many distinct things end at subst?\n// Ending at subst:   (b ijk ) lmn c xyz  ... c such that zyxbcnmlkji are sorted leftovers\n                   or   b ijk lmn c xyz .... c\n// Might as well not include xyz\n+ sum_{i=1..n-1} n!/(i+1)! * (i+1)\n\n// Simplified claim:\nif it includes min-incr, then it's always unique;\nif it includes subst, only count if it came from the end (j = 1) (in which case it always matches)\notherwise, it's just some delta-N match or it's all distinct\n\nn*n! * (n*n! + 1) / 2\n- n! * n * (n+1) / 2\n- sum_{i=1..n-1} n! / (i+1)! * i * n * (n-i)\n+ sum_{i=1..n} n! / (n-i)!\n+ sum_{i=1..n} n! - n! / (n-i)!\n+ sum_{i=1..n-1} n! / (i+1)! * n\n\n= n*n! * (n*n! + 1) / 2\n- n! * n * (n+1) / 2\n- sum_{i=1..n-1} n! / (i+1)! * n * (i * (n-i) - 1)\n+ n * n!\n\n= n*n! * (n*n! - n + 2) / 2\n- sum_{i=1..n-1} n! / (i+1)! * n * (i * (n-i) - 1)\n'''\n\ndef fact(n):\n    res = 1\n    for i in range(1,n+1):\n        res *= i\n    return res\n\ndef f(n):\n    l = fact(n) * n\n    ans = l * (l-n+2) // 2\n    for i in range(1,n):\n        ans -= fact(n) // fact(i+1) * n * (i * (n-i) - 1)\n    return ans\n\n#print(f(int(input())) % 998244353)\n\ndef g(n):\n    M = 998244353\n    p = n\n    a = 0\n    for i in range(n,1,-1):\n        a=(a+p*(i-1)*(n-i+1)-p)%M\n        p=p*i%M\n    a=(p*(p-n+2)-a-a)%M\n    if a&1:a+=M\n    return a//2\n\nprint(g(int(input())))\n"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
